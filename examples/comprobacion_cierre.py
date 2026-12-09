"""Evidencia reproducible de CP-007 y relevo docente. Solo bases temporales."""
import argparse
from contextlib import closing
from datetime import datetime, timezone
import json
from pathlib import Path
import tempfile
from app import academics as a, auth, courses, enrollments, groups, payments, teacher_courses, database
from app.version import current_commit
from examples.fixture_accounts import seed_users


def run(output):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    report = {'executed_at':datetime.now(timezone.utc).isoformat(), 'code_commit':current_commit(), 'environment':'Laboratorio aislado, datos ficticios', 'cases':[]}
    def case(identifier, requirement, inputs, expected, observed):
        report['cases'].append(dict(id=identifier, requirement=requirement, inputs=inputs, expected=expected, observed=observed, result='PASS'))
    d = dict(id='director',role='international_director',active=True)
    c = dict(id='coord',role='country_coordinator',country='MX',active=True)
    admin = dict(id='admin',role='site_admin',country='MX',site_id='CDMX',active=True)
    old = dict(id='old-teacher',role='teacher',active=True)
    new = dict(id='new-teacher',role='teacher',active=True)
    student = lambda uid: dict(id=uid,role='student',active=True)
    at = datetime(2026,12,1,tzinfo=timezone.utc)
    with tempfile.TemporaryDirectory() as tmp, closing(a.connect(Path(tmp)/'cierre.sqlite3')) as db:
        report['engine'] = database.version_info(db)
        seed_users(db, [('A','student'),('B','student'),('inactive','student'),('wrong-profile','teacher'),('old-teacher','teacher'),('new-teacher','teacher')])
        with db:
            db.execute("UPDATE users SET active=0 WHERE id='inactive'")
        cid = courses.create(db,d,dict(name='Programa de formación internacional',description='Prueba de aceptación',objectives='Recorrido y relevo',attendance_min=80,grade_min=70))['id']
        courses.publish(db,d,cid)
        teacher_courses.set_enabled(db,cid,old['id'],True,d['id'])
        gid = groups.create(db,c,cid,'Grupo de comprobación final','MX','CDMX',old['id'],3)['id']
        groups.set_price(db,d,gid,'350.00');groups.open_enrollment(db,c,gid)
        counts = lambda: {table:db.execute('SELECT COUNT(*) FROM '+table).fetchone()[0] for table in ('enrollments','payment_attempts','enrollment_events')}
        for identifier, uid in [('CP-007','inexistente'),('CP-007-I','inactive'),('CP-007-P','wrong-profile')]:
            before = counts()
            try: enrollments.reserve(db,student(uid),gid,clock=lambda:at)
            except PermissionError as exc: message=str(exc)
            else: raise AssertionError('La inscripción inválida fue permitida')
            after=counts();assert before==after
            case(identifier,'RF-003 / DAT-007',{'student_id':uid,'before':before},'Rechazar sin reserva, pago ni eventos nuevos',{'error':message,'after':after})
        reservations={}
        for uid in ('A','B'):
            reserved=enrollments.reserve(db,student(uid),gid,clock=lambda:at)
            paid=payments.respond(db,student(uid),reserved['payment']['id'],'approved',clock=lambda:at)
            reservations[uid]=paid
        sid=a.create_session(db,admin,gid,'Sesión aplicable',datetime(2026,12,2,12),'https://example.org/sesion')
        a.set_session_state(db,admin,sid,'CELEBRADA')
        for uid in ('A','B'):
            a.record(db,old,gid,uid,'attendance',uid=='A',sid)
            a.record(db,old,gid,uid,'grade',70)
        original_events=[dict(r) for r in db.execute('SELECT * FROM academic_events ORDER BY id')]
        teacher_courses.set_enabled(db,cid,old['id'],False,d['id'])
        try:a.record(db,old,gid,'A','grade',90,reason='Intento tras revocación')
        except PermissionError as exc:blocked=str(exc)
        else:raise AssertionError('El docente revocado pudo capturar')
        assert a.value_at(db,gid,'A','grade')=='70'
        case('DOC-01','RN-DIC-02',{'teacher':'old-teacher','enabled':False,'attempted_grade':90},'Bloquear la captura y conservar 70',{'error':blocked,'grade':'70'})
        teacher_courses.set_enabled(db,cid,new['id'],True,d['id'])
        a.replace_teacher(db,c,gid,new['id'],'Revocación y sustitución autorizada')
        assert [dict(r) for r in db.execute('SELECT * FROM academic_events ORDER BY id')][:len(original_events)]==original_events
        a.record(db,new,gid,'A','grade',80,reason='Continuidad con sustituto')
        assert a.value_at(db,gid,'A','grade')=='80'
        case('DOC-02','RN-DIC-03',{'replacement':'new-teacher','enabled':True,'old_grade':70},'Conservar registros y autoría; permitir continuar al sustituto',{'new_grade':80,'previous_events_preserved':True,'teacher_id':groups.load(db,gid)['teacher_id']})
        a.close_group(db,c,gid)
        cert=a.issue(db,admin,gid,'A');(output/'Constancia_A.pdf').write_bytes(a.download_certificate(db,student('A'),cert['id']))
        result_a=a.result(db,student('A'),gid,'A')
        assert result_a['eligible'] and result_a['attendance']=='100' and result_a['grade']=='80'
        case('REC-A','T1–T4 / RF-LA-003',{'student':'A','group_id':gid,'enrollment':reservations['A']},'Mismo estudiante: reserva, pago, asistencia, cierre y constancia',{'present':1,'total':1,'grade':80,'certificate':cert,'pdf':'Constancia_A.pdf'})
        try:a.issue(db,admin,gid,'B')
        except ValueError as exc:rejection=str(exc)
        else:raise AssertionError('Se emitió para B sin asistencia')
        assert 'Asistencia inferior' in rejection
        case('REC-B','RF-LA-003',{'student':'B','same_group_id':gid,'present':0,'total':1,'grade':70},'Rechazar por asistencia inferior al 80 %',{'error':rejection,'certificate':a.result(db,admin,gid,'B')['certificate']})
    (output/'comprobacion.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',default='docs/evidencias/cierre_2026-12-09/local')
    report=run(parser.parse_args().output_dir)
    print(json.dumps({'cases':len(report['cases']),'results':[{k:c[k] for k in ('id','result')} for c in report['cases']]},ensure_ascii=False))
