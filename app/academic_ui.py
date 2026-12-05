"""Pantallas conectadas a identidad del servidor y reglas académicas."""
from contextlib import closing
from functools import partial
from datetime import date, datetime, time
from zoneinfo import ZoneInfo
from app import academics as a, auth, groups, database
from app.horarios import ZONAS_HORARIAS
from app.presentacion import ROLE_NAMES, account_name, course_name, group_name
from html import escape


def require_login(st):
    from app.recorrido import DB
    try:
        connection = a.connect(DB)
    except database.DB_ERRORS:
        st.error('No se pudo conectar a la base de datos del piloto.')
        st.stop()
        return
    with closing(connection) as db:
        token = st.session_state.get('login_token')
        if token:
            try:
                actor = auth.resolve(db, token)
                st.sidebar.markdown('<div class="rai-account"><strong>' + escape(account_name(actor['username'])) + '</strong><small>' + escape(ROLE_NAMES.get(actor['role'], actor['role'])) + '</small></div>', unsafe_allow_html=True)
                if st.sidebar.button('Cerrar sesión'):
                    auth.logout(db, token)
                    st.session_state.clear()
                    st.rerun()
                return actor
            except PermissionError:
                st.session_state.pop('login_token', None)
        with st.container(key='rai_login'):
            brand, access = st.columns([1.08, 1], gap='large', vertical_alignment='center')
            with brand:
                st.markdown("""
                <section class="rai-login-hero">
                  <div class="rai-eyebrow">Aprender sin fronteras</div>
                  <div class="rai-mark">RAI</div>
                  <h2>Red Aprende<br>Internacional</h2>
                  <p>Tu formación, tus sesiones y tus constancias.<br>Un espacio que conecta nuestras tres sedes.</p>
                  <div class="rai-countries"><span>México</span><span>Colombia</span><span>España</span></div>
                </section>
                """, unsafe_allow_html=True)
            with access:
                st.title('Iniciar sesión')
                st.write('Bienvenido. Accede con la cuenta que te fue asignada.')
                with st.form('login'):
                    username = st.text_input('Usuario', placeholder='Escribe tu usuario', autocomplete='username')
                    password = st.text_input('Contraseña', type='password', placeholder='Escribe tu contraseña', autocomplete='current-password')
                    if st.form_submit_button('Entrar', use_container_width=True):
                        try:
                            st.session_state['login_token'] = auth.login(db, username, password)
                            st.rerun()
                        except PermissionError as exc:
                            st.error(str(exc))
                st.markdown('<p class="rai-login-note">¿Necesitas acceso? Comunícate con la administración de tu sede.<br>Versión de demostración con datos ficticios y pagos simulados.</p>', unsafe_allow_html=True)
        st.stop()


def visible_groups(db, actor):
    items = groups.list_groups(db, actor)
    if actor['role'] == 'student':
        confirmed = {r[0] for r in db.execute("SELECT group_id FROM enrollments WHERE student_id=? AND status='confirmed'", (actor['id'],))}
        items = [item for item in items if item['id'] in confirmed]
    return items


def select_group(st, db, actor):
    items = visible_groups(db, actor)
    if not items:
        st.info('No hay grupos disponibles para esta cuenta.')
        return None
    indexed = {item['id']: item for item in items}
    key = st.selectbox('Grupo', list(indexed), format_func=lambda key: group_name(indexed[key]['name']))
    return indexed[key]


def show_sessions(st, db, actor):
    group = select_group(st, db, actor)
    if group is None:
        return
    gid = group['id']
    site_admin = actor['role'] == 'site_admin'
    if site_admin and not a.closed(db, gid):
        with st.form('create_session'):
            name = st.text_input('Nombre de sesión')
            day = st.date_input('Fecha de sede', value=date(2026, 11, 30))
            hour = st.time_input('Hora de sede', value=time(18))
            link = st.text_input('Enlace HTTPS')
            if st.form_submit_button('Registrar sesión vinculada'):
                a.create_session(db, actor, gid, name, datetime.combine(day, hour), link)
                st.rerun()
    country = st.selectbox('Zona del usuario', list(ZONAS_HORARIAS))
    items = [dict(r) for r in db.execute('SELECT * FROM sesiones WHERE grupo_id=? ORDER BY fecha_utc', (gid,))]
    for item in items:
        with st.container(border=True):
            st.subheader(item['nombre'])
            st.write(item['estado'])
            instant = datetime.fromisoformat(item['fecha_utc'])
            for label, zone in [('Sede', group['timezone']), ('Usuario', ZONAS_HORARIAS[country])]:
                st.write(label + ': ' + instant.astimezone(ZoneInfo(zone)).strftime('%d/%m/%Y %H:%M %Z'))
            if item['estado'] == 'PROGRAMADA':
                if actor['role'] in ('student', 'teacher'):
                    st.link_button('Acceder a sesión', item['enlace'])
                if site_admin and st.button('Cancelar sesión vinculada', key='cancel'+item['id']):
                    change_session(db, actor, item['id'], 'CANCELADA')
                    st.rerun()
                if site_admin and st.button('Marcar celebrada', key='held'+item['id']):
                    change_session(db, actor, item['id'], 'CELEBRADA')
                    st.rerun()
            if site_admin and item['estado'] == 'CANCELADA' and not a.closed(db, gid) and not any(x['sesion_original_id'] == item['id'] for x in items):
                with st.form('reschedule'+item['id']):
                    day = st.date_input('Nueva fecha', value=instant.astimezone(ZoneInfo(group['timezone'])).date())
                    hour = st.time_input('Nueva hora', value=time(18))
                    link = st.text_input('Nuevo enlace HTTPS', value=item['enlace'])
                    if st.form_submit_button('Reprogramar sesión vinculada'):
                        a.create_session(db, actor, gid, item['nombre'], datetime.combine(day, hour), link, item['id'])
                        st.rerun()


change_session = a.set_session_state


def show(st, db, actor, page):
    group = select_group(st, db, actor)
    if group is None:
        return
    gid = group['id']
    ids = [actor['id']] if actor['role'] == 'student' else a.students(db, gid)
    if not ids:
        st.info('No hay estudiantes con inscripción confirmada.')
        return
    names = {identifier: db.execute('SELECT username FROM users WHERE id=?', (identifier,)).fetchone() for identifier in ids}
    student = st.selectbox('Estudiante', ids, format_func=lambda key: account_name(names[key][0]) if names[key] else key)
    state = a.result(db, actor, gid, student)
    st.write('Asistencia: ' + state['attendance'])
    st.caption(f"Presentes: {state['present']} / Celebradas aplicables: {state['total']}")
    st.write('Calificación: ' + (state['grade'] or 'Pendiente'))
    if state['reasons']:
        st.warning(' · '.join(state['reasons']))
    if page == 'Constancias':
        if actor['role'] == 'site_admin' and st.button('Emitir constancia'):
            a.issue(db, actor, gid, student)
            st.rerun()
        if state['certificate']:
            certificate = state['certificate']
            with st.container(border=True):
                st.subheader('Constancia vigente')
                st.write(account_name(certificate['student_name']))
                st.write(course_name(certificate['course_name']))
                st.caption(group_name(certificate['group_name']))
                st.caption('Emitida el ' + datetime.fromisoformat(certificate['issued_at']).strftime('%d/%m/%Y'))
                st.caption('Folio: ' + certificate['id'])
            from app.recorrido import DB
            generate = partial(a.download_for_session, DB, st.session_state['login_token'], state['certificate']['id'])
            st.download_button('Descargar constancia', generate,
                               file_name='constancia-' + state['certificate']['id'] + '.pdf', mime='application/pdf')
        return
    if actor['role'] == 'teacher':
        with st.form('grade'):
            grade = st.number_input('Calificación final', min_value=0.0, max_value=100.0, value=float(state['grade'] or 0))
            reason = st.text_input('Motivo de corrección o solicitud')
            if st.form_submit_button('Guardar calificación'):
                save_or_request(db, actor, gid, student, 'grade', grade, reason)
                st.rerun()
        for item in a.required_sessions(db, gid, student):
            with st.form('attendance'+item['id']):
                old = a.value_at(db, gid, student, 'attendance', item['id'])
                present = st.checkbox('Presente · ' + item['nombre'], value=old == '1')
                reason = st.text_input('Motivo de corrección o solicitud')
                if st.form_submit_button('Guardar asistencia'):
                    save_or_request(db, actor, gid, student, 'attendance', present, reason, item['id'])
                    st.rerun()
    if actor['role'] == 'country_coordinator' and st.button('Cerrar académicamente'):
        a.close_group(db, actor, gid)
        st.rerun()
    if actor['role'] == 'student':
        return
    for row in db.execute('SELECT * FROM academic_corrections WHERE group_id=? ORDER BY requested_at', (gid,)).fetchall():
        st.write(f"Corrección {row['id']} · {row['field']} · {row['old_value']} → {row['new_value']} · {row['reason']}")
        if actor['role'] == 'country_coordinator' and not row['authorized_by'] and st.button('Autorizar', key='auth'+row['id']):
            a.authorize_correction(db, actor, row['id'])
            st.rerun()
        if actor['role'] == 'teacher' and row['requested_by'] == actor['id'] and row['authorized_by'] and not row['executed_at'] and st.button('Aplicar cambio autorizado', key='apply'+row['id']):
            a.apply_correction(db, actor, row['id'])
            st.rerun()


def save_or_request(db, actor, gid, student, field, value, reason, session_id=None):
    if a.closed(db, gid):
        return a.request_correction(db, actor, gid, student, field, value, reason, session_id)
    return a.record(db, actor, gid, student, field, value, session_id, reason)
