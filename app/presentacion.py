"""Nombres de presentación; conserva identificadores e historial del sistema."""
from html import escape

COURSE_NAME = 'Programa de formación internacional'
LEGACY_COURSE = 'RAI · Piloto Arteaga'
ROLE_NAMES = {
    'international_director': 'Dirección Internacional',
    'country_coordinator': 'Coordinación de País',
    'site_admin': 'Administración de Sede',
    'teacher': 'Docente', 'student': 'Estudiante',
}
GROUP_NAMES = {'Piloto MX': 'Ciudad de México · Grupo 01',
               'Piloto CO': 'Bogotá · Grupo 01', 'Piloto ES': 'Madrid · Grupo 01'}
PAGE_DESCRIPTIONS = {
    'Cursos': 'Conoce la oferta de formación y los requisitos de cada curso.',
    'Grupos': 'Elige una sede, consulta los lugares disponibles y solicita tu inscripción.',
    'Inscripciones': 'Consulta tus solicitudes, el estado de tu reserva y tus pagos simulados.',
    'Sesiones vinculadas': 'Consulta tus sesiones y su horario en la zona que te corresponde.',
    'Académico': 'Revisa la asistencia, la evaluación y el cierre de cada grupo.',
    'Constancias': 'Consulta los requisitos y descarga tus constancias vigentes.',
    'Usuarios y habilitaciones': 'Gestiona el directorio y las habilitaciones según los permisos de tu perfil.',
}

def course_name(value):
    return COURSE_NAME if value == LEGACY_COURSE else value

def group_name(value):
    return GROUP_NAMES.get(value, value)

def account_name(value):
    return {'estudiante_a': 'Estudiante A', 'estudiante_b': 'Estudiante B'}.get(value, value)

def course_description(value):
    return 'Formación en línea con grupos y sesiones coordinados entre México, Colombia y España.' if value == 'Datos ficticios del piloto' else value

def course_objectives(value):
    return 'Completar el curso, dar seguimiento al aprendizaje y consultar la constancia al cumplir los requisitos.' if value == 'Demostrar el recorrido integrado' else value

def badge(value):
    return '<span class="rai-badge">' + escape(value) + '</span>'
