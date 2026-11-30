import sys,io,json,time,re,inspect,unittest
from datetime import datetime,timezone
from unittest.mock import patch
from pathlib import Path
sys.path.insert(0,str(Path.cwd()))
sys.path.insert(0,str(Path.cwd()/'tests'))
from app import enrollments
from test_integridad_fabian import IntegrityTests
original=enrollments.reserve
source=inspect.getsource(original)
pattern=r'        if db.execute\("SELECT 1 FROM users WHERE id=\? AND role=\'student\' AND active=1",\n                      \(actor\[\'id\'\],\)\).fetchone\(\) is None:\n            raise PermissionError\(\'Se requiere un estudiante existente y activo.\'\)\n'
mutated,n=re.subn(pattern,'',source)
assert n==1
ns=dict(enrollments.__dict__);exec(compile(mutated,'<ejercicio-controlado>','exec'),ns)
def run(names):
 out=io.StringIO();result=unittest.TextTestRunner(stream=out,verbosity=2).run(unittest.TestSuite(IntegrityTests(n) for n in names));return result,out.getvalue()
with patch.object(enrollments,'reserve',ns['reserve']):
 result,before=run(['test_unknown_student'])
assert len(result.failures)==1 and not result.errors,before
detected=datetime.now(timezone.utc);t0=time.monotonic()
# Corrección controlada: retirar la mutación y reinstalar la validación ya integrada.
enrollments.reserve=original
result,after=run(['test_unknown_student','test_inactive_student_despite_active_actor','test_nonstudent_account_despite_student_actor','test_existing_active_student'])
verified=datetime.now(timezone.utc);elapsed=time.monotonic()-t0
assert result.wasSuccessful(),after
p=Path('docs/evidencias/cierre_2026-11-30');p.mkdir(exist_ok=True)
data={'tipo':'Ejercicio controlado de regresión y restauración; NO incidente real ni tiempo de desarrollo de una corrección nueva','commit_base':'85be1e4; código funcional probado f004115','entrada':'Identidad declarada de estudiante inexistente; base SQLite temporal y grupo abierto','problema_inyectado':'Retiro temporal en memoria de validación de existencia, perfil y estado activo','antes':'La prueba test_unknown_student detecta el fallo: PermissionError no lanzado','deteccion_utc':detected.isoformat(),'verificacion_utc':verified.isoformat(),'duracion_segundos':elapsed,'duracion_horas':elapsed/3600,'meta_horas':48,'cumple_en_ejercicio':elapsed/3600<=48,'correccion':'Restauración de función original con validación transaccional; sin cambios en archivos productivos','salida':'4/4 verificaciones aprobadas: desconocido, inactivo, perfil incorrecto rechazados sin efectos; estudiante válido admitido','limitacion':'Mide restauración/verificación de un control conocido en laboratorio; no estima respuesta a incidentes reales ni cierra CP-007 ante la clienta'}
(p/'seguridad_ejercicio.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
(p/'seguridad_ejercicio.txt').write_text('ANTES (fallo inyectado esperado)\n'+before+'\nDESPUÉS (corrección verificada)\n'+after)
print(json.dumps(data,ensure_ascii=False,indent=2))
