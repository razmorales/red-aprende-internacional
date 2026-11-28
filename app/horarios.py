
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

ZONAS_HORARIAS = {
    "México": "America/Mexico_City",
    "Colombia": "America/Bogota",
    "España": "Europe/Madrid"
}


def convertir_horario(fecha_hora, pais_origen, pais_destino):
    """Convierte una fecha y hora entre dos países."""

    if pais_origen not in ZONAS_HORARIAS:
        raise ValueError("País de origen no válido.")

    if pais_destino not in ZONAS_HORARIAS:
        raise ValueError("País de destino no válido.")

    zona_origen = ZoneInfo(ZONAS_HORARIAS[pais_origen])
    zona_destino = ZoneInfo(ZONAS_HORARIAS[pais_destino])

    if fecha_hora.tzinfo is not None:
        raise ValueError("Se requiere una fecha y hora local sin zona.")

    candidatos = set()

    for fold in (0, 1):
        local = fecha_hora.replace(
            tzinfo=zona_origen, fold=fold
        )
        utc = local.astimezone(timezone.utc)

        if utc.astimezone(zona_origen).replace(
            tzinfo=None
        ) == fecha_hora:
            candidatos.add(utc)

    if len(candidatos) != 1:
        raise ValueError(
            "La hora local es ambigua o inexistente."
        )

    instante = candidatos.pop()

    return instante.astimezone(zona_destino)


def obtener_horarios(fecha_hora, pais_origen):
    """Obtiene el horario equivalente en los tres países."""

    resultados = {}

    for pais in ZONAS_HORARIAS:
        horario = convertir_horario(
            fecha_hora, pais_origen, pais
        )

        resultados[pais] = {
            "fecha": horario.strftime("%d/%m/%Y"),
            "hora": horario.strftime("%H:%M"),
            "zona": ZONAS_HORARIAS[pais]
        }

    return resultados


if __name__ == "__main__":
    fecha = datetime(2026, 11, 10, 18, 0)

    horarios = obtener_horarios(fecha, "México")

    for pais, datos in horarios.items():
        print(
            f"{pais}: {datos['fecha']} | "
            f"{datos['hora']} | {datos['zona']}"
        )
