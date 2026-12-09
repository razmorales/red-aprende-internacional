"""Reglas académicas transaccionales. actor debe proceder de auth.resolve."""
from app import database
import json
from decimal import Decimal, InvalidOperation
from datetime import datetime, timezone
from urllib.parse import urlsplit
from uuid import uuid4
from app import auth, courses, enrollments, groups, user_directory, teacher_courses


def connect(path):
    db = enrollments.connect(path)
    try:
        auth.initialize(db)
        user_directory.initialize(db)
        database.ensure_schema(db, 'academics-v1', _initialize)
        return db
    except BaseException:
        db.close()
        raise


def _initialize(db):
    database.schema_script(db, '''
        CREATE TABLE IF NOT EXISTS sesiones (
            id TEXT PRIMARY KEY, grupo_id TEXT NOT NULL, nombre TEXT NOT NULL,
            sede TEXT NOT NULL, fecha_utc TEXT NOT NULL, enlace TEXT NOT NULL,
            estado TEXT NOT NULL DEFAULT 'PROGRAMADA'
                CHECK(estado IN ('PROGRAMADA','CANCELADA','CELEBRADA')),
            sesion_original_id TEXT REFERENCES sesiones(id)
        );
        CREATE TABLE IF NOT EXISTS academic_groups (
            group_id TEXT PRIMARY KEY REFERENCES groups(id), closed_by TEXT, closed_at TEXT
        );
        CREATE TABLE IF NOT EXISTS attendance (
            session_id TEXT NOT NULL REFERENCES sesiones(id), student_id TEXT NOT NULL,
            present INTEGER NOT NULL CHECK(present IN (0,1)),
            PRIMARY KEY(session_id,student_id)
        );
        CREATE TABLE IF NOT EXISTS grades (
            group_id TEXT NOT NULL REFERENCES groups(id), student_id TEXT NOT NULL,
            grade TEXT NOT NULL, PRIMARY KEY(group_id,student_id)
        );
        CREATE TABLE IF NOT EXISTS certificates (
            id TEXT PRIMARY KEY, group_id TEXT NOT NULL REFERENCES groups(id),
            student_id TEXT NOT NULL, student_name TEXT NOT NULL, course_name TEXT NOT NULL,
            group_name TEXT NOT NULL, issued_at TEXT NOT NULL, issued_by TEXT NOT NULL,
            invalidated_at TEXT, reason TEXT, previous_id TEXT REFERENCES certificates(id)
        );
        CREATE UNIQUE INDEX IF NOT EXISTS active_certificate
            ON certificates(group_id,student_id) WHERE invalidated_at IS NULL;
        CREATE TABLE IF NOT EXISTS academic_events (
            id INTEGER PRIMARY KEY, group_id TEXT NOT NULL, actor_id TEXT NOT NULL,
            action TEXT NOT NULL, before_json TEXT, after_json TEXT, reason TEXT, occurred_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS academic_corrections (
            id TEXT PRIMARY KEY, group_id TEXT NOT NULL REFERENCES groups(id), student_id TEXT NOT NULL,
            field TEXT NOT NULL CHECK(field IN ('grade','attendance')), session_id TEXT,
            old_value TEXT NOT NULL, new_value TEXT NOT NULL, reason TEXT NOT NULL,
            requested_by TEXT NOT NULL, requested_at TEXT NOT NULL,
            authorized_by TEXT, authorized_at TEXT, executed_by TEXT, executed_at TEXT
        );
    ''')
    with db:
        database.begin_write(db)
        if 'sesion_original_id' not in database.column_names(db, 'sesiones'):
            suffix = ' DEFERRABLE INITIALLY IMMEDIATE' if database.is_postgres(db) else ''
            db.execute('ALTER TABLE sesiones ADD COLUMN sesion_original_id TEXT REFERENCES sesiones(id)' + suffix)
        db.execute('CREATE UNIQUE INDEX IF NOT EXISTS idx_sesion_original ON sesiones(sesion_original_id)')


def audit(db, actor, group_id, action, before=None, after=None, reason=None):
    db.execute('''INSERT INTO academic_events
        (group_id,actor_id,action,before_json,after_json,reason,occurred_at) VALUES (?,?,?,?,?,?,?)''',
        (group_id, actor['id'], action, json.dumps(before), json.dumps(after), reason, groups.now()))


def authorize(actor, group, action):
    groups.identity(actor)
    role = actor['role']
    site = role == 'site_admin' and actor.get('country') == group['country'] and actor.get('site_id') == group['site_id']
    teacher = role == 'teacher' and actor['id'] == group['teacher_id']
    coordinator = role == 'country_coordinator' and actor.get('country') == group['country']
    allowed = {'read': site or teacher or coordinator or role == 'international_director',
               'sessions': site, 'record': teacher, 'close': coordinator,
               'authorize': coordinator, 'issue': site}
    if not allowed.get(action, False):
        raise PermissionError('Operación fuera del perfil, país, sede o grupo asignado.')


def closed(db, group_id):
    row = db.execute('SELECT closed_at FROM academic_groups WHERE group_id=?', (group_id,)).fetchone()
    return bool(row and row['closed_at'])


def ensure_open(db, group_id):
    if closed(db, group_id):
        raise ValueError('El grupo está cerrado. Se requiere una corrección autorizada.')


def authorize_record(db, actor, group_id):
    group = groups.load(db, group_id)
    authorize(actor, group, 'record')
    if not teacher_courses.is_enabled(db, group['course_id'], actor['id']):
        raise PermissionError('La habilitación docente fue revocada o no está vigente para este curso.')


def replace_teacher(db, actor, group_id, teacher_id, reason):
    """Relevo autorizado; conserva datos y autores anteriores. Decisión del 8/12."""
    if not isinstance(reason, str) or not reason.strip():
        raise ValueError('Indica el motivo del relevo.')
    with db:
        database.begin_write(db)
        before = groups.load(db, group_id)
        groups.coordinator(actor, before['country'])
        ensure_open(db, group_id)
        if not teacher_courses.is_enabled(db, before['course_id'], teacher_id):
            raise ValueError('El sustituto requiere habilitación vigente para el curso.')
        if before['teacher_id'] == teacher_id:
            raise ValueError('Selecciona un docente distinto del actual.')
        db.execute('UPDATE groups SET teacher_id=?,updated_at=? WHERE id=?',
                   (teacher_id, groups.now(), group_id))
        after = groups.load(db, group_id)
        groups.record(db, actor, 'teacher_replaced', before, after)
        audit(db, actor, group_id, 'teacher_replaced', before['teacher_id'], teacher_id, reason.strip())
    return after


def students(db, group_id):
    return [r['student_id'] for r in db.execute("SELECT DISTINCT student_id FROM enrollments WHERE group_id=? AND status='confirmed' ORDER BY student_id", (group_id,))]


def confirmed(db, group_id, student_id):
    row = db.execute("SELECT id,reserved_at FROM enrollments WHERE group_id=? AND student_id=? AND status='confirmed'", (group_id, student_id)).fetchone()
    if row is None:
        raise ValueError('Se requiere una inscripción confirmada.')
    event = db.execute("SELECT occurred_at FROM enrollment_events WHERE enrollment_id=? AND action='confirmed' ORDER BY id DESC LIMIT 1", (row['id'],)).fetchone()
    return event['occurred_at'] if event else row['reserved_at']


def session(db, session_id):
    row = db.execute('SELECT * FROM sesiones WHERE id=?', (session_id,)).fetchone()
    if row is None:
        raise ValueError('Sesión inexistente.')
    return dict(row)


def required_sessions(db, group_id, student_id):
    start = datetime.fromisoformat(confirmed(db, group_id, student_id))
    return [dict(r) for r in db.execute("SELECT * FROM sesiones WHERE grupo_id=? AND estado='CELEBRADA' ORDER BY fecha_utc", (group_id,))
            if datetime.fromisoformat(r['fecha_utc']) >= start]


def create_session(db, actor, group_id, name, local_datetime, link, original_id=None):
    from app.horarios import convertir_horario
    with db:
        database.begin_write(db)
        group = groups.load(db, group_id)
        authorize(actor, group, 'sessions')
        ensure_open(db, group_id)
        if not name.strip() or urlsplit(link).scheme != 'https' or not urlsplit(link).hostname:
            raise ValueError('Nombre y enlace HTTPS válidos obligatorios.')
        site = {'MX': 'México', 'CO': 'Colombia', 'ES': 'España'}[group['country']]
        at = convertir_horario(local_datetime, site, site).astimezone(timezone.utc).isoformat()
        if original_id:
            old = session(db, original_id)
            if old['grupo_id'] != group_id or old['estado'] != 'CANCELADA':
                raise ValueError('La sesión original debe estar cancelada y pertenecer al grupo.')
            if at == old['fecha_utc']:
                raise ValueError('La nueva fecha debe ser diferente.')
            if db.execute('SELECT 1 FROM sesiones WHERE sesion_original_id=?', (original_id,)).fetchone():
                raise ValueError('La sesión ya fue reprogramada.')
        identifier = str(uuid4())
        db.execute('''INSERT INTO sesiones(id,grupo_id,nombre,sede,fecha_utc,enlace,estado,sesion_original_id)
            VALUES (?,?,?,?,?,?,'PROGRAMADA',?)''', (identifier, group_id, name.strip(), site, at, link, original_id))
        audit(db, actor, group_id, 'session_created', after=session(db, identifier))
    return identifier


def set_session_state(db, actor, session_id, state):
    if state not in ('CELEBRADA', 'CANCELADA'):
        raise ValueError('Estado inválido.')
    with db:
        database.begin_write(db)
        old = session(db, session_id)
        group = groups.load(db, old['grupo_id'])
        authorize(actor, group, 'sessions')
        ensure_open(db, group['id'])
        if old['estado'] != 'PROGRAMADA':
            raise ValueError('Solo se cambia una sesión programada.')
        if state == 'CELEBRADA' and datetime.fromisoformat(old['fecha_utc']) > datetime.now(timezone.utc):
            raise ValueError('Una sesión futura no puede marcarse como celebrada.')
        db.execute('UPDATE sesiones SET estado=? WHERE id=?', (state, session_id))
        audit(db, actor, group['id'], 'session_state', old, session(db, session_id))


def normalize(field, value):
    if field == 'attendance':
        if type(value) is not bool:
            raise ValueError('La asistencia debe ser presente o ausente.')
        return '1' if value else '0'
    if field != 'grade' or isinstance(value, bool):
        raise ValueError('Campo académico inválido.')
    try:
        number = Decimal(str(value))
        if not number.is_finite() or not 0 <= number <= 100:
            raise ValueError
    except (InvalidOperation, ValueError):
        raise ValueError('La calificación debe estar entre 0 y 100.') from None
    return str(number)


def value_at(db, group_id, student_id, field, session_id=None):
    confirmed(db, group_id, student_id)
    if field == 'attendance':
        if session_id not in {r['id'] for r in required_sessions(db, group_id, student_id)}:
            raise ValueError('La sesión no es celebrada o no corresponde al estudiante.')
        row = db.execute('SELECT present FROM attendance WHERE session_id=? AND student_id=?', (session_id, student_id)).fetchone()
    else:
        if session_id is not None:
            raise ValueError('La calificación final corresponde al grupo.')
        row = db.execute('SELECT grade FROM grades WHERE group_id=? AND student_id=?', (group_id, student_id)).fetchone()
    return str(row[0]) if row else None


def write_value(db, group_id, student_id, field, value, session_id=None):
    if field == 'attendance':
        db.execute('INSERT INTO attendance VALUES (?,?,?) ON CONFLICT(session_id,student_id) DO UPDATE SET present=excluded.present',
                   (session_id, student_id, int(value)))
    else:
        db.execute('INSERT INTO grades VALUES (?,?,?) ON CONFLICT(group_id,student_id) DO UPDATE SET grade=excluded.grade',
                   (group_id, student_id, value))


def record(db, actor, group_id, student_id, field, value, session_id=None, reason=None):
    value = normalize(field, value)
    with db:
        database.begin_write(db)
        authorize_record(db, actor, group_id)
        ensure_open(db, group_id)
        old = value_at(db, group_id, student_id, field, session_id)
        if old is not None and old != value and not (reason and reason.strip()):
            raise ValueError('Indica el motivo de la corrección.')
        write_value(db, group_id, student_id, field, value, session_id)
        audit(db, actor, group_id, field, {'student': student_id, 'session': session_id, 'value': old},
              {'student': student_id, 'session': session_id, 'value': value}, reason)


def result(db, actor, group_id, student_id):
    group = groups.load(db, group_id)
    groups.identity(actor)
    if not (actor['role'] == 'student' and actor['id'] == student_id):
        authorize(actor, group, 'read')
    required = required_sessions(db, group_id, student_id)
    present = 0
    missing = 0
    for item in required:
        value = value_at(db, group_id, student_id, 'attendance', item['id'])
        missing += value is None
        present += value == '1'
    grade = value_at(db, group_id, student_id, 'grade')
    course = courses.load(db, group['course_id'])
    reasons = []
    if not closed(db, group_id):
        reasons.append('Grupo sin cierre académico')
    if not required:
        reasons.append('Asistencia no calculable')
    if missing:
        reasons.append('Registros de asistencia incompletos')
    # Comparación por productos: evita redondear porcentajes cerca del umbral.
    if required and Decimal(present * 100) < Decimal(course['attendance_min']) * len(required):
        reasons.append('Asistencia inferior al mínimo')
    if grade is None:
        reasons.append('Calificación pendiente')
    elif Decimal(grade) < Decimal(course['grade_min']):
        reasons.append('Calificación inferior al mínimo')
    certificate = db.execute('SELECT * FROM certificates WHERE group_id=? AND student_id=? AND invalidated_at IS NULL', (group_id, student_id)).fetchone()
    return {'student_id': student_id, 'present': present, 'total': len(required), 'missing': missing,
            'attendance': str(Decimal(present * 100) / len(required)) if required else 'Asistencia no calculable',
            'grade': grade, 'eligible': not reasons, 'reasons': reasons,
            'certificate': dict(certificate) if certificate else None}


def close_group(db, actor, group_id):
    with db:
        database.begin_write(db)
        authorize(actor, groups.load(db, group_id), 'close')
        if closed(db, group_id):
            return
        planned = db.execute("SELECT id,nombre FROM sesiones WHERE grupo_id=? AND estado='PROGRAMADA' ORDER BY fecha_utc,id", (group_id,)).fetchall()
        if planned:
            detail = '; '.join(f"{item['nombre']} ({item['id']})" for item in planned)
            raise ValueError('Hay sesiones pendientes de celebración o cancelación: ' + detail)
        missing = []
        for student_id in students(db, group_id):
            row = result(db, actor, group_id, student_id)
            for item in required_sessions(db, group_id, student_id):
                if value_at(db, group_id, student_id, 'attendance', item['id']) is None:
                    missing.append(f"{student_id}: asistencia de {item['nombre']} ({item['id']})")
            if row['grade'] is None:
                missing.append(f"{student_id}: calificación final")
        if missing:
            raise ValueError('Registros incompletos: ' + '; '.join(missing))
        db.execute('INSERT INTO academic_groups VALUES (?,?,?)', (group_id, actor['id'], groups.now()))
        audit(db, actor, group_id, 'closed')


def issue(db, actor, group_id, student_id):
    with db:
        database.begin_write(db)
        group = groups.load(db, group_id)
        authorize(actor, group, 'issue')
        row = result(db, actor, group_id, student_id)
        if not row['eligible']:
            raise ValueError('; '.join(row['reasons']))
        if row['certificate']:
            return row['certificate']
        previous = db.execute('SELECT c.id FROM certificates c WHERE c.group_id=? AND c.student_id=? AND NOT EXISTS (SELECT 1 FROM certificates n WHERE n.previous_id=c.id) ORDER BY c.issued_at DESC,c.id DESC LIMIT 1', (group_id, student_id)).fetchone()
        user = db.execute('SELECT username FROM users WHERE id=?', (student_id,)).fetchone()
        course = courses.load(db, group['course_id'])
        identifier = str(uuid4())
        db.execute('''INSERT INTO certificates(id,group_id,student_id,student_name,course_name,group_name,issued_at,issued_by,previous_id)
            VALUES (?,?,?,?,?,?,?,?,?)''', (identifier, group_id, student_id, user['username'] if user else student_id,
            course['name'], group['name'], groups.now(), actor['id'], previous['id'] if previous else None))
        audit(db, actor, group_id, 'certificate_issued', after=identifier)
        return dict(db.execute('SELECT * FROM certificates WHERE id=?', (identifier,)).fetchone())


def request_correction(db, actor, group_id, student_id, field, value, reason, session_id=None):
    value = normalize(field, value)
    with db:
        database.begin_write(db)
        authorize_record(db, actor, group_id)
        if not closed(db, group_id) or not reason.strip():
            raise ValueError('La solicitud requiere grupo cerrado y motivo.')
        old = value_at(db, group_id, student_id, field, session_id)
        if old is None or old == value:
            raise ValueError('La corrección requiere un registro existente y un valor diferente.')
        identifier = str(uuid4())
        db.execute('''INSERT INTO academic_corrections
            (id,group_id,student_id,field,session_id,old_value,new_value,reason,requested_by,requested_at)
            VALUES (?,?,?,?,?,?,?,?,?,?)''', (identifier, group_id, student_id, field, session_id, old, value, reason, actor['id'], groups.now()))
        audit(db, actor, group_id, 'correction_requested', after=identifier, reason=reason)
        return identifier


def correction(db, identifier):
    row = db.execute('SELECT * FROM academic_corrections WHERE id=?', (identifier,)).fetchone()
    if row is None:
        raise ValueError('Solicitud inexistente.')
    return dict(row)


def authorize_correction(db, actor, identifier):
    with db:
        database.begin_write(db)
        row = correction(db, identifier)
        authorize(actor, groups.load(db, row['group_id']), 'authorize')
        if actor['id'] == row['requested_by']:
            raise PermissionError('No puedes autorizar tu propia solicitud.')
        if row['authorized_by'] or row['executed_at']:
            raise ValueError('La solicitud ya fue autorizada o aplicada.')
        db.execute('UPDATE academic_corrections SET authorized_by=?,authorized_at=? WHERE id=?', (actor['id'], groups.now(), identifier))
        audit(db, actor, row['group_id'], 'correction_authorized', after=identifier)


def apply_correction(db, actor, identifier):
    with db:
        database.begin_write(db)
        row = correction(db, identifier)
        authorize_record(db, actor, row['group_id'])
        if actor['id'] != row['requested_by'] or not row['authorized_by'] or row['authorized_by'] == actor['id']:
            raise PermissionError('Solo el docente solicitante aplica el cambio autorizado por otra persona.')
        if row['executed_at']:
            raise ValueError('La corrección ya fue aplicada.')
        old = value_at(db, row['group_id'], row['student_id'], row['field'], row['session_id'])
        if old != row['old_value']:
            raise ValueError('El registro cambió. Solicita una nueva autorización.')
        write_value(db, row['group_id'], row['student_id'], row['field'], row['new_value'], row['session_id'])
        at = groups.now()
        db.execute('UPDATE academic_corrections SET executed_by=?,executed_at=? WHERE id=?', (actor['id'], at, identifier))
        db.execute('''UPDATE certificates SET invalidated_at=?,reason=?
            WHERE group_id=? AND student_id=? AND invalidated_at IS NULL''', (at, row['reason'], row['group_id'], row['student_id']))
        audit(db, actor, row['group_id'], 'correction_applied', row['old_value'], row['new_value'], row['reason'])


def download_certificate(db, actor, certificate_id):
    """Lee el registro vigente, valida acceso y genera PDF sin emitir otro folio."""
    from app.certificate_pdf import render_pdf
    with db:
        database.begin_write(db)
        groups.identity(actor)
        row = db.execute('SELECT * FROM certificates WHERE id=?', (certificate_id,)).fetchone()
        if row is None:
            raise ValueError('La constancia no existe.')
        item = dict(row)
        group = groups.load(db, item['group_id'])
        if not (actor['role'] == 'student' and actor['id'] == item['student_id']):
            authorize(actor, group, 'read')
        if item['invalidated_at']:
            raise ValueError('La constancia fue invalidada. Consulta la sustituta vigente.')
        current = result(db, actor, group['id'], item['student_id'])
        if not current['eligible'] or not current['certificate'] or current['certificate']['id'] != certificate_id:
            raise ValueError('La constancia no está vigente o no cumple los requisitos actuales.')
        return render_pdf(item)


def download_for_session(path, token, certificate_id):
    """Generación diferida al descargar: sesión y registro actuales del servidor."""
    from contextlib import closing
    with closing(connect(path)) as db:
        actor = auth.resolve(db, token)
        return download_certificate(db, actor, certificate_id)
