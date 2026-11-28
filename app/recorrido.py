"""Interfaz de integración LOCAL. Identidades ficticias, nunca autenticación real."""
from contextlib import closing
from decimal import Decimal
from pathlib import Path
from datetime import datetime, timezone
import importlib
import sqlite3

DB = str(Path(__file__).resolve().parents[1] / 'rai_integracion_demo.sqlite3')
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
    for nombre in ('Demo México A','Demo México B'):
        grupo = next((x for x in g.list_groups(db, coord, curso['id']) if x['name']==nombre),None)
        if grupo is None:
            grupo = g.create(db,coord,curso['id'],nombre,'MX','CDMX','demo-teacher-ja',2,teacher_is_enabled=lambda cid,tid: tid=='demo-teacher-ja')
        if grupo['status']=='draft':
            g.set_price(db,director,grupo['id'],'350.00')
            g.open_enrollment(db,coord,grupo['id'])
    return curso['id']

def mostrar_recorrido(pagina):
    import streamlit as st
    st.title(pagina)
    st.warning('Laboratorio local con identidades ficticias. No usar datos reales ni publicar como servicio autenticado.')
    try:
        m = cargar_modulos()
    except ImportError as exc:
        st.info('Falta incorporar la rama feature/grupos-fabian (incluye cursos de Raziel).')
        st.caption(str(exc))
        return
    actor = ACTORES[st.sidebar.selectbox('Perfil de laboratorio',list(ACTORES),key='perfil_demo')]
    try:
        with closing(m['enrollments'].connect(DB)) as db:
            if st.sidebar.button('Preparar datos ficticios'):
                preparar_demo(m,db)
                st.sidebar.success('Catálogo demo preparado.')
            if pagina=='Sesiones vinculadas':
                mostrar_sesiones_vinculadas(st,m,db,actor)
            elif pagina=='Cursos':
                for c in m['courses'].list_courses(db,actor):
                    with st.container(border=True):
                        st.subheader(c['name']); st.write(c['description']); st.caption(c['status'])
                        st.write(f"Asistencia mínima: {c['attendance_min']} % · Nota mínima: {c['grade_min']}/100")
                        st.write(c['objectives'])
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
                items=m['group_catalog'].list_available(db,actor)
                if not items: st.info('No hay grupos visibles. Prepara datos ficticios desde el menú.')
                for g in items:
                    with st.container(border=True):
                        st.subheader(g['name']); st.write(g['course_name']); st.caption(g['site_name']+' · '+g['timezone'])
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
                if actor['role']!='student': st.info('Selecciona Estudiante demo para consultar sus propias inscripciones.'); return
                ids=propias(db,actor)
                if not ids: st.info('Solicita una inscripción desde Grupos.')
                for eid in ids:
                    result=m['enrollments'].get(db,actor,eid); e=result['enrollment']; p=result['payment']
                    with st.container(border=True):
                        st.subheader('Inscripción '+eid[:8]); st.caption('Grupo: '+e['group_id'])
                        estados={'reserved':'Reserva vigente','confirmed':'Confirmada','rejected':'Rechazada','expired':'Vencida','cancelled':'Cancelada'}
                        st.write(estados.get(e['status'],e['status'])); st.write('Vence (UTC): '+e['expires_at'])
                        st.write('Pago simulado: '+importe(p['amount_minor'],p['currency'])); st.caption('Intento: '+p['id'])
                        st.write('Estado del pago: '+p['status'])
                        if p['status'] in ('pending','expired') and p['responded_at'] is None:
                            a,b=st.columns(2)
                            for col,out,label in ((a,'approved','Simular aprobación'),(b,'rejected','Simular rechazo')):
                                if col.button(label,key=out+p['id']):
                                    m['payments'].respond(db,actor,p['id'],out); st.rerun()
                        if p['status']=='approved_late': st.warning('Aprobación tardía: no confirma la inscripción.')
            elif pagina in ('Académico','Constancias'):
                st.info('Integración académica pendiente de Luis. No se fabrican calificaciones ni constancias.')
                if actor['role']=='student':
                    st.write('Grupos con inscripción confirmada:',len(grupos_confirmados(db,actor)))
                st.warning('Asistencia no calculable mientras no se disponga de sesiones celebradas y registros académicos verificables. Emisión deshabilitada.')
                if pagina=='Constancias': st.button('Emitir constancia',disabled=True)
    except (ValueError,PermissionError,sqlite3.Error) as exc:
        st.error(str(exc))


def mostrar_sesiones_vinculadas(st,m,db,actor):
    from app import sesiones
    from app.horarios import ZONAS_HORARIAS
    from zoneinfo import ZoneInfo
    from datetime import date,time
    sesiones.actualizar_estructura()
    paises={'MX':'México','CO':'Colombia','ES':'España'}
    if actor['role']=='student':
        ids=grupos_confirmados(db,actor)
        grupos=[g for g in m['groups'].list_groups(db,actor) if g['id'] in ids]
    elif actor['role']=='site_admin':
        grupos=m['groups'].list_groups(db,actor)
    else:
        st.info('Selecciona estudiante o administración de sede demo.'); return
    if not grupos: st.info('No hay grupos autorizados para esta vista.'); return
    indice={g['id']:g for g in grupos}
    gid=st.selectbox('Grupo vinculado',list(indice),format_func=lambda x:indice[x]['name'])
    g=indice[gid]; sede=paises[g['country']]
    if actor['role']=='site_admin':
        with st.form('sesion_vinculada'):
            nombre=st.text_input('Nombre de sesión'); fecha=st.date_input('Fecha de sede',value=date(2026,11,30)); hora=st.time_input('Hora de sede',value=time(18)); enlace=st.text_input('Enlace HTTPS de prueba')
            if st.form_submit_button('Registrar sesión vinculada'):
                sesiones.registrar_sesion(gid,nombre,sede,datetime.combine(fecha,hora),enlace); st.rerun()
    pais=st.selectbox('Zona del usuario',list(ZONAS_HORARIAS))
    items=[x for x in sesiones.consultar_sesiones() if x['grupo_id']==gid]
    if not items: st.info('No hay sesiones vinculadas a este grupo.')
    for item in items:
        with st.container(border=True):
            st.subheader(item['nombre']); st.write(item['estado'])
            instante=datetime.fromisoformat(item['fecha_utc'])
            for etiqueta,zona in [('Sede',g['timezone']),('Usuario',ZONAS_HORARIAS[pais])]:
                st.write(etiqueta+': '+instante.astimezone(ZoneInfo(zona)).strftime('%d/%m/%Y %H:%M %Z'))
            if item['estado']=='PROGRAMADA':
                if actor['role']=='student': st.link_button('Acceder a sesión',item['enlace'])
                if actor['role']=='site_admin' and st.button('Cancelar sesión vinculada',key='cv'+item['id']):
                    sesiones.cancelar_sesion(item['id']); st.rerun()
            else: st.info('Acceso no disponible.')
            if item['estado']=='CANCELADA' and actor['role']=='site_admin' and not any(x.get('sesion_original_id')==item['id'] for x in items):
                with st.form('rv'+item['id']):
                    fecha=st.date_input('Nueva fecha',value=instante.astimezone(ZoneInfo(g['timezone'])).date()); hora=st.time_input('Nueva hora',value=time(18)); enlace=st.text_input('Enlace',value=item['enlace'])
                    if st.form_submit_button('Reprogramar sesión vinculada'):
                        sesiones.reprogramar_sesion(item['id'],datetime.combine(fecha,hora),enlace); st.rerun()
