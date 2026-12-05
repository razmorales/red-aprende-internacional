"""Interfaz del piloto local con cuentas e identidades resueltas por el servidor."""
from app import database
from app.presentacion import course_name, course_description, course_objectives, group_name, badge, PAGE_DESCRIPTIONS
from contextlib import closing
from app import academics, teacher_courses
from decimal import Decimal
from pathlib import Path
from datetime import datetime, timezone
import importlib
import sqlite3
import os

DB = database.configured_path(Path(__file__).resolve().parents[1] / 'rai_integracion_demo.sqlite3')
ACTORES = {
    'Estudiante demo': {'id':'demo-student-ja','role':'student','active':True},
    'Dirección demo': {'id':'demo-director-ja','role':'international_director','active':True},
    'Coordinación México demo': {'id':'demo-coord-ja','role':'country_coordinator','active':True,'country':'MX'},
    'Administración México demo': {'id':'demo-admin-ja','role':'site_admin','active':True,'country':'MX','site_id':'CDMX'},
}
MODULOS = ('courses','groups','enrollments','payments','group_catalog')

def cargar_modulos():
    return {name: importlib.import_module('app.'+name) for name in MODULOS}

def importe(minor, moneda):
    return f'{Decimal(minor)/100:,.2f} {moneda}' if minor is not None else 'Sin precio fijado'

def propias(db, actor):
    if actor.get('role') != 'student' or actor.get('active') is not True:
        raise PermissionError('Consulta exclusiva del estudiante demo.')
    return [r[0] for r in db.execute('SELECT id FROM enrollments WHERE student_id=? ORDER BY reserved_at DESC', (actor['id'],))]

def grupos_confirmados(db, actor):
    if actor.get('role') != 'student' or actor.get('active') is not True:
        raise PermissionError('Consulta exclusiva del estudiante demo.')
    return {r[0] for r in db.execute("SELECT group_id FROM enrollments WHERE student_id=? AND status='confirmed'", (actor['id'],))}

def preparar_demo(m, db):
    """Semilla explícita y repetible, únicamente para la base de demostración."""
    director = ACTORES['Dirección demo']; coord = ACTORES['Coordinación México demo']
    c, g = m['courses'], m['groups']
    cursos = c.list_courses(db, director)
    curso = next((x for x in cursos if x['name']=='RAI demo · Introducción a Python'), None)
    if curso is None:
        curso = c.create(db, director, dict(name='RAI demo · Introducción a Python',description='Datos ficticios para integración',objectives='Resolver ejercicios básicos',attendance_min=80,grade_min=70))
    curso = c.publish(db, director, curso['id'])
    teacher_courses.enable(db, curso['id'], 'demo-teacher-ja')
    for nombre in ('Demo México A','Demo México B'):
        grupo = next((x for x in g.list_groups(db, coord, curso['id']) if x['name']==nombre),None)
        if grupo is None:
            grupo = g.create(db,coord,curso['id'],nombre,'MX','CDMX','demo-teacher-ja',2,teacher_is_enabled=lambda cid,tid: teacher_courses.is_enabled(db, cid, tid))
        if grupo['status']=='draft':
            g.set_price(db,director,grupo['id'],'350.00')
            g.open_enrollment(db,coord,grupo['id'])
    return curso['id']

def mostrar_recorrido(pagina, actor=None):
    import streamlit as st
    st.title('Sesiones' if pagina == 'Sesiones vinculadas' else pagina)
    st.caption(PAGE_DESCRIPTIONS.get(pagina, 'Red Aprende Internacional'))
    try:
        m = cargar_modulos()
    except ImportError as exc:
        st.info('Falta incorporar la rama feature/grupos-fabian (incluye cursos de Raziel).')
        st.caption(str(exc))
        return
    if actor is None:
        raise PermissionError('Se requiere una cuenta autenticada.')
    try:
        with closing(academics.connect(DB)) as db:

            if pagina=='Sesiones vinculadas':
                mostrar_sesiones_vinculadas(st,m,db,actor)
            elif pagina=='Cursos':
                for c in m['courses'].list_courses(db,actor):
                    with st.container(border=True):
                        st.subheader(course_name(c['name'])); st.markdown(badge({'published':'Publicado','draft':'Borrador'}.get(c['status'],c['status'])), unsafe_allow_html=True); st.write(course_description(c['description']))
                        st.write(f"Asistencia mínima: {c['attendance_min']} % · Nota mínima: {c['grade_min']}/100")
                        st.write(course_objectives(c['objectives']))
                if actor['role']=='international_director':
                    with st.form('curso_demo'):
                        name=st.text_input('Nombre'); desc=st.text_area('Descripción'); obj=st.text_area('Objetivos')
                        a=st.number_input('Asistencia mínima (%)',0,100,80); n=st.number_input('Nota mínima',0,100,70)
                        publicar=st.checkbox('Publicar después de registrar')
                        if st.form_submit_button('Registrar curso'):
                            c=m['courses'].create(db,actor,dict(name=name,description=desc,objectives=obj,attendance_min=a,grade_min=n))
                            if publicar: m['courses'].publish(db,actor,c['id'])
                            st.rerun()
                    for c in m['courses'].list_courses(db,actor):
                        if c['status']=='draft' and st.button('Publicar '+c['name'],key='pub'+c['id']):
                            m['courses'].publish(db,actor,c['id']); st.rerun()
            elif pagina=='Grupos':
                from app.group_ui import mostrar as mostrar_gestion_grupos
                mostrar_gestion_grupos(st, db, actor)
                if actor['role'] == 'site_admin':
                    with st.form('capacity_authorized'):
                        target = st.text_input('Identificador del grupo para modificar cupo')
                        capacity = st.number_input('Nuevo cupo', min_value=1, value=10)
                        if st.form_submit_button('Modificar cupo'):
                            m['enrollments'].set_capacity(db, actor, target, int(capacity))
                            st.success('Cupo actualizado en la sede autorizada.')
                items=m['group_catalog'].list_available(db,actor)
                if not items: st.info('No hay grupos disponibles para tu perfil. Consulta con la administración de tu sede.')
                for g in items:
                    with st.container(border=True):
                        st.subheader(group_name(g['name'])); st.write(course_name(g['course_name'])); st.caption(g['site_name']+' · '+g['timezone'])
                        st.write(importe(g['price_minor'],g['currency']))
                        st.metric('Lugares disponibles',g['available'])
                        if g['available']<=0: st.warning('Grupo lleno. Consulta alternativas del mismo curso.')
                        if actor['role']=='student' and g['available']>0:
                            if st.button('Solicitar inscripción',key='reserve'+g['id']):
                                try:
                                    result=m['enrollments'].reserve(db,actor,g['id'])
                                    st.success('Reserva creada por 30 minutos. Ve a Inscripciones para simular el pago.')
                                    st.caption(result['enrollment']['id'])
                                except m['enrollments'].FullGroup as exc:
                                    st.warning(str(exc)); st.write([x['name'] for x in exc.alternatives])
            elif pagina=='Inscripciones':
                if actor['role']!='student': st.info('La consulta de esta página corresponde a la cuenta del estudiante.'); return
                ids=propias(db,actor)
                if not ids: st.info('Solicita una inscripción desde Grupos.')
                for eid in ids:
                    result=m['enrollments'].get(db,actor,eid); e=result['enrollment']; p=result['payment']
                    with st.container(border=True):
                        st.subheader('Inscripción '+eid[:8]); st.caption(group_name(m['groups'].load(db,e['group_id'])['name']))
                        estados={'reserved':'Reserva vigente','confirmed':'Confirmada','rejected':'Rechazada','expired':'Vencida','cancelled':'Cancelada'}
                        st.write(estados.get(e['status'],e['status'])); st.write('Vence (UTC): '+e['expires_at'])
                        st.write('Pago simulado: '+importe(p['amount_minor'],p['currency'])); st.caption('Intento: '+p['id'])
                        st.write('Estado del pago: '+{'pending':'Pendiente','approved':'Aprobado','rejected':'Rechazado','expired':'Vencido','approved_late':'Aprobado fuera de plazo'}.get(p['status'],p['status']))
                        if p['status'] in ('pending','expired') and p['responded_at'] is None:
                            a,b=st.columns(2)
                            for col,out,label in ((a,'approved','Simular aprobación'),(b,'rejected','Simular rechazo')):
                                if col.button(label,key=out+p['id']):
                                    m['payments'].respond(db,actor,p['id'],out); st.rerun()
                        if p['status']=='approved_late': st.warning('Aprobación tardía: no confirma la inscripción.')
            elif pagina == 'Usuarios y habilitaciones':
                from app.directory_ui import show
                show(st, db, actor)
            elif pagina in ('Académico','Constancias'):
                from app.academic_ui import show
                show(st, db, actor, pagina)
    except (ValueError, PermissionError) as exc:
        st.error(str(exc))
    except database.DB_ERRORS:
        st.error('No se pudo completar la operación de base de datos. Intenta nuevamente.')


def mostrar_sesiones_vinculadas(st, m, db, actor):
    from app.academic_ui import show_sessions
    show_sessions(st, db, actor)
