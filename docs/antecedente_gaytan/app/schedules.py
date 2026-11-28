"""Horarios internacionales de Red Aprende Internacional (aporte de José Ángel).

Módulo independiente, sin dependencias externas salvo la base de datos de zonas
horarias IANA que Python expone mediante zoneinfo (en Windows: pip install tzdata).
No sustituye los permisos de servidor ni las reglas académicas de Luis Antonio.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

SITES = {
    'MX': {'name': 'Ciudad de México', 'zone': 'America/Mexico_City', 'currency': 'MXN'},
    'CO': {'name': 'Bogotá', 'zone': 'America/Bogota', 'currency': 'COP'},
    'ES': {'name': 'Madrid', 'zone': 'Europe/Madrid', 'currency': 'EUR'},
}
VALID_STATUSES = {'scheduled', 'held', 'cancelled', 'rescheduled'}
UTC = timezone.utc


class ScheduleError(ValueError):
    """Datos inválidos o ambigüedad de fecha/hora de una sesión."""


def _zone(name: str) -> ZoneInfo:
    if name not in {item['zone'] for item in SITES.values()}:
        raise ScheduleError(f'Zona horaria no admitida en el piloto: {name!r}')
    try:
        return ZoneInfo(name)
    except ZoneInfoNotFoundError as exc:
        raise ScheduleError('No hay datos IANA de zonas horarias. Instale tzdata.') from exc


def _local_datetime(value: str, zone_name: str) -> datetime:
    """Convierte una fecha local de sede a fecha aware; rechaza hora inexistente/ambigua.

    Recibir 'YYYY-MM-DDTHH:MM:SS' SIN offset, porque el offset depende de la sede
    y fecha. Se exige resolución explícita cuando el reloj se repite por DST.
    """
    if not isinstance(value, str):
        raise ScheduleError('La fecha de la sesión debe ser texto ISO 8601.')
    try:
        naive = datetime.fromisoformat(value)
    except ValueError as exc:
        raise ScheduleError('Fecha/hora inválida; use YYYY-MM-DDTHH:MM.') from exc
    if naive.tzinfo is not None:
        raise ScheduleError('Indique la hora local de sede sin offset; la zona se registra aparte.')
    zone = _zone(zone_name)
    first = naive.replace(tzinfo=zone, fold=0)
    second = naive.replace(tzinfo=zone, fold=1)
    # Si cambia el offset entre fold=0 y fold=1, no se puede decidir qué
    # instante quiso registrar el usuario; una hora inexistente también cambia.
    if first.utcoffset() != second.utcoffset():
        if first.astimezone(UTC).astimezone(zone).replace(tzinfo=None) != naive:
            raise ScheduleError('Hora inexistente por cambio de horario de verano.')
        raise ScheduleError('Hora ambigua por cambio de horario de verano: confirme el instante.')
    if first.astimezone(UTC).astimezone(zone).replace(tzinfo=None) != naive:
        raise ScheduleError('La hora local no existe en la zona horaria indicada.')
    return first


def _https_url(value: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ScheduleError('Se requiere un enlace HTTPS de sesión.')
    clean = value.strip()
    parts = urlsplit(clean)
    if parts.scheme != 'https' or not parts.hostname or parts.username or parts.password:
        raise ScheduleError('El enlace debe ser HTTPS válido, sin credenciales embebidas.')
    return clean


def create_session(session_id: str, group_id: str, start_local: str, venue_zone: str,
                   meeting_url: str, duration_minutes: int = 60) -> dict:
    """Crea un registro interoperable con app/courses.py, sin guardarlo en BD.

    El módulo de grupos será quien lo almacene, verifique cupos y valide rol/sede.
    """
    if not isinstance(session_id, str) or not session_id.strip():
        raise ScheduleError('La sesión requiere identificador.')
    if not isinstance(group_id, str) or not group_id.strip():
        raise ScheduleError('El grupo requiere identificador.')
    if type(duration_minutes) is not int or not 1 <= duration_minutes <= 1440:
        raise ScheduleError('La duración debe estar entre 1 y 1440 minutos.')
    local = _local_datetime(start_local, venue_zone)
    return {
        'id': session_id.strip(), 'group_id': group_id.strip(),
        'starts_at_utc': local.astimezone(UTC).isoformat(),
        'venue_zone': venue_zone, 'duration_minutes': duration_minutes,
        'meeting_url': _https_url(meeting_url), 'status': 'scheduled',
        'replaces_session_id': None,
    }


def session_view(session: dict, viewer_zone: str, *, may_view_link: bool = False) -> dict:
    """Representa un mismo instante en horario de sede y del espectador.

    may_view_link debe ser una decisión del backend autenticado, NUNCA del JS.
    """
    if not isinstance(session, dict) or session.get('status') not in VALID_STATUSES:
        raise ScheduleError('Registro de sesión inválido.')
    venue = _zone(session['venue_zone'])
    viewer = _zone(viewer_zone)
    try:
        utc_start = datetime.fromisoformat(session['starts_at_utc'])
    except (TypeError, ValueError) as exc:
        raise ScheduleError('Inicio UTC inválido.') from exc
    if utc_start.tzinfo is None or utc_start.utcoffset() != timedelta(0):
        raise ScheduleError('El inicio debe incluir UTC explícito.')
    sede = utc_start.astimezone(venue)
    local = utc_start.astimezone(viewer)
    status = session['status']
    return {
        'id': session['id'], 'group_id': session['group_id'],
        'starts_at_utc': utc_start.isoformat(), 'status': status,
        'venue': {'zone': session['venue_zone'], 'date': sede.date().isoformat(),
                  'time': sede.strftime('%H:%M'), 'offset': sede.strftime('%z')},
        'viewer': {'zone': viewer_zone, 'date': local.date().isoformat(),
                   'time': local.strftime('%H:%M'), 'offset': local.strftime('%z')},
        # Un enlace solo se devuelve cuando lo habilitó el servidor y la sesión
        # está programada; no se entrega al mostrar registros cancelados.
        'meeting_url': session['meeting_url'] if may_view_link and status == 'scheduled' else None,
        'replaces_session_id': session.get('replaces_session_id'),
        'attendance_instruction': ('No contabilizar esta sesión cancelada/reprogramada como ausencia.'
                                   if status in {'cancelled', 'rescheduled'} else None),
    }


def cancel_session(session: dict, *, reason: str) -> dict:
    """Devuelve nuevo estado; el módulo académico implementará el denominador."""
    if session.get('status') != 'scheduled':
        raise ScheduleError('Solo se puede cancelar una sesión programada.')
    if not isinstance(reason, str) or not reason.strip():
        raise ScheduleError('La cancelación requiere motivo.')
    return {**session, 'status': 'cancelled', 'cancel_reason': reason.strip()}


def reschedule_session(session: dict, *, new_id: str, new_start_local: str) -> tuple[dict, dict]:
    """Conserva la sesión original y crea otra enlazada para no duplicar conteos."""
    if session.get('status') != 'scheduled':
        raise ScheduleError('Solo se puede reprogramar una sesión programada.')
    if new_id == session['id']:
        raise ScheduleError('La nueva sesión debe tener otro identificador.')
    new = create_session(new_id, session['group_id'], new_start_local,
                         session['venue_zone'], session['meeting_url'],
                         session['duration_minutes'])
    new['replaces_session_id'] = session['id']
    return {**session, 'status': 'rescheduled'}, new
