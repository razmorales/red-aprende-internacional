"""Evidencia de reserva y pagos para revisión escrita; solo bases temporales."""
from app import database
import argparse
import json
import platform
import sqlite3
import subprocess
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from examples.fixture_accounts import seed_users
from app import teacher_courses
from app import courses, enrollments, groups, payments
from examples.demo_fabian import run as run_concurrent_demo

A = dict(id='revision-estudiante-mx', role='student', active=True, country='MX')
DIRECTOR = dict(id='revision-direccion', role='international_director', active=True)
COORD = dict(id='revision-coordinacion-es', role='country_coordinator', active=True, country='ES')
START = datetime(2026, 11, 29, 16, 0, tzinfo=timezone.utc)


def run():
    report = {
        'executed_at_mexico': datetime.now(ZoneInfo('America/Mexico_City')).isoformat(),
        'code_commit': subprocess.check_output(['git','rev-parse','HEAD'], text=True).strip(),
        'environment': {'python': platform.python_version(), 'platform': platform.platform()},
        'conditions': ['Bases de prueba aisladas y datos ficticios.',
                       'Reloj de servidor inyectado; no se esperaron treinta minutos reales.',
                       'Esta evidencia ejecuta reglas del dominio; no simula un despliegue web.',
                       'Cuentas sintéticas persistidas y habilitación docente por curso; login se verifica en la suite integrada.'],
        'cases': []}
    with tempfile.TemporaryDirectory() as tmp:
        db = enrollments.connect(Path(tmp)/'limites.sqlite3')
        try:
            report['environment'].update(database.version_info(db))
            course = courses.create(db, DIRECTOR, dict(name='Curso de revisión escrita',
                description='Datos ficticios', objectives='Verificar reserva y pago',
                attendance_min=80, grade_min=70))
            courses.publish(db, DIRECTOR, course['id'])
            seed_users(db, [(A['id'], 'student'), ('revision-docente', 'teacher')])
            teacher_courses.enable(db, course['id'], 'revision-docente')

            def prepare(name):
                g = groups.create(db, COORD, course['id'], name, 'ES','MAD','revision-docente',1,
                                  teacher_is_enabled=lambda c,t: teacher_courses.is_enabled(db, c, t))
                groups.set_price(db, DIRECTOR, g['id'], '45.50')
                g = groups.open_enrollment(db, COORD, g['id'])
                return g, enrollments.reserve(db, A, g['id'], clock=lambda: START)

            def snapshot(g, at):
                counts = {r['status']:r['n'] for r in db.execute(
                    'SELECT status,COUNT(*) n FROM enrollments WHERE group_id=? GROUP BY status',(g['id'],))}
                offer = next(x for x in enrollments.offer(db,A,course['id'],clock=lambda:at) if x['id']==g['id'])
                occupied = db.execute("SELECT COUNT(*) FROM enrollments WHERE group_id=? AND (status='confirmed' OR (status='reserved' AND expires_at>?))",(g['id'],enrollments.stamp(at))).fetchone()[0]
                assert occupied <= g['capacity']
                assert offer['available'] == g['capacity'] - occupied
                return dict(capacity=g['capacity'],occupied=occupied,available=offer['available'],statuses=counts)

            def record(identifier, name, requirement, expected, actual):
                report['cases'].append(dict(id=identifier,name=name,requirement=requirement,
                    expected=expected,actual=actual,result='PASS'))

            g,r = prepare('Reserva')
            initial = snapshot(g,START)
            assert r['enrollment']['status']=='reserved' and r['payment']['status']=='pending'
            assert datetime.fromisoformat(r['enrollment']['expires_at']) == START+timedelta(minutes=30)
            assert initial['occupied']==1 and initial['available']==0
            record('RV-01','Reserva con cupo','RF-003/RF-004; acta 1.1; RN-028-03',
                'Reserva por 30 minutos, pago pendiente y un solo lugar ocupado.',
                dict(requested_at=START.isoformat(),operation=r,group=initial))

            before=START+timedelta(minutes=30)-timedelta(microseconds=1)
            paid=payments.respond(db,A,r['payment']['id'],'approved',clock=lambda:before)
            state=snapshot(g,before)
            assert paid['enrollment']['status']=='confirmed' and paid['payment']['status']=='approved'
            assert paid['enrollment']['id']==r['enrollment']['id'] and state['occupied']==1
            record('RV-02','Pago un microsegundo antes del límite','RN-028-01; RF-003/RF-004',
                'Confirma la reserva existente sin ocupar otro lugar.',dict(response_at=before.isoformat(),operation=paid,group=state))

            for identifier,name,outcome,offset,expected in [
                ('RV-03','Pago rechazado','rejected',timedelta(minutes=1),'rejected'),
                ('RV-04','Reserva vencida sin respuesta',None,timedelta(minutes=30),'expired'),
                ('RV-05','Pago aprobado en el límite exacto','approved',timedelta(minutes=30),'expired')]:
                g,r=prepare(name)
                at=START+offset
                observed=(payments.respond(db,A,r['payment']['id'],outcome,clock=lambda:at)
                          if outcome else enrollments.get(db,A,r['enrollment']['id'],clock=lambda:at))
                state=snapshot(g,at)
                assert observed['enrollment']['status']==expected and state['available']==1
                expected_payment='approved_late' if identifier=='RV-05' else expected
                assert observed['payment']['status']==expected_payment
                record(identifier,name,'RF-003/RF-004; RN-028-01; acta 1.1',
                       'Sin inscripción confirmada; cupo liberado; resultado e historial conservados.',
                       dict(requested_at=START.isoformat(),expires_at=r['enrollment']['expires_at'],
                            response_at=at.isoformat(),operation=observed,group=state))
        finally:
            db.close()
        # Usa dos conexiones e hilos liberados por la misma barrera; no dos llamadas secuenciales.
        concurrent=run_concurrent_demo(Path(tmp)/'concurrencia.sqlite3')
        for case_id,index in [('RV-06',0),('RV-07',5),('RV-08',1)]:
            case=concurrent['scenarios'][index]
            report['cases'].append(dict(id=case_id,name=case['case'],requirement=case['requirement'],
                expected=case['expected'],actual=case['actual'],result=case['result']))
    return report


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',default='docs/evidencias/revision_veronica_2026-11-29.json')
    args=parser.parse_args()
    report=run()
    path=Path(args.output)
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    for item in report['cases']:
        print(item['id'],item['result'],item['name'])
    print('Evidencia:',path)
    if any(item['result'] != 'PASS' for item in report['cases']):
        raise SystemExit(1)

if __name__=='__main__':
    main()
