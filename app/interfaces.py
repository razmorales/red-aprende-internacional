
import streamlit as st
from datetime import datetime, date, time
from zoneinfo import ZoneInfo

from app.horarios import ZONAS_HORARIAS

from app.sesiones import (
    actualizar_estructura,
    registrar_sesion,
    consultar_sesiones,
    cancelar_sesion,
    reprogramar_sesion
)


def mostrar_sesiones():

    actualizar_estructura()

    st.title("Gestión de sesiones")

    st.info(
        "Entorno de demostración local. "
        "Permisos pendientes de integración."
    )

    tab1, tab2 = st.tabs([
        "Registrar sesión",
        "Consultar sesiones"
    ])

    # REGISTRO DE SESIONES

    with tab1:

        st.subheader("Programar una nueva sesión")

        with st.form("formulario_sesion"):

            grupo = st.text_input(
                "Identificador del grupo",
                value="GRP-MX-01"
            )

            nombre = st.text_input(
                "Nombre de la sesión"
            )

            sede = st.selectbox(
                "Sede organizadora",
                list(ZONAS_HORARIAS.keys())
            )

            col1, col2 = st.columns(2)

            with col1:
                fecha = st.date_input(
                    "Fecha",
                    value=date(2026, 11, 10)
                )

            with col2:
                hora = st.time_input(
                    "Hora",
                    value=time(18, 0)
                )

            enlace = st.text_input(
                "Enlace de videoconferencia",
                placeholder="https://example.com/"
            )

            guardar = st.form_submit_button(
                "Guardar sesión"
            )

            if guardar:

                try:

                    identificador = registrar_sesion(
                        grupo,
                        nombre,
                        sede,
                        datetime.combine(fecha, hora),
                        enlace
                    )

                    st.success(
                        "Sesión registrada correctamente."
                    )

                    st.caption(
                        f"Identificador: {identificador}"
                    )

                except ValueError as error:

                    st.error(str(error))

    # CONSULTA DE SESIONES

    with tab2:

        st.subheader("Sesiones registradas")

        pais_usuario = st.selectbox(
            "País desde el que consultas",
            list(ZONAS_HORARIAS.keys())
        )

        sesiones = consultar_sesiones()

        if not sesiones:
            st.info("Todavía no hay sesiones registradas.")

        for sesion in sesiones:

            with st.container(border=True):

                st.subheader(sesion["nombre"])

                st.caption(
                    f"Grupo: {sesion['grupo_id']}"
                )

                st.write(
                    f"Sede organizadora: {sesion['sede']}"
                )

                if sesion.get("sesion_original_id"):

                    st.info(
                        "Esta sesión corresponde a "
                        "una reprogramación."
                    )

                    st.caption(
                        "Sesión original: "
                        f"{sesion['sesion_original_id']}"
                    )

                instante = datetime.fromisoformat(
                    sesion["fecha_utc"]
                )

                horario_sede = instante.astimezone(
                    ZoneInfo(
                        ZONAS_HORARIAS[sesion["sede"]]
                    )
                )

                horario_usuario = instante.astimezone(
                    ZoneInfo(
                        ZONAS_HORARIAS[pais_usuario]
                    )
                )

                col1, col2 = st.columns(2)

                with col1:

                    st.metric(
                        "Horario de sede",
                        horario_sede.strftime("%H:%M")
                    )

                    st.write(
                        horario_sede.strftime("%d/%m/%Y")
                    )

                    st.caption(str(horario_sede.tzinfo))

                with col2:

                    st.metric(
                        "Tu horario local",
                        horario_usuario.strftime("%H:%M")
                    )

                    st.write(
                        horario_usuario.strftime("%d/%m/%Y")
                    )

                    st.caption(str(horario_usuario.tzinfo))

                with st.expander(
                    "Ver horarios de los tres países"
                ):

                    for pais, zona in ZONAS_HORARIAS.items():

                        horario = instante.astimezone(
                            ZoneInfo(zona)
                        )

                        st.write(
                            f"{pais}: "
                            f"{horario.strftime('%d/%m/%Y %H:%M')}"
                            f" | {zona}"
                        )

                # SESIÓN PROGRAMADA

                if sesion["estado"] == "PROGRAMADA":

                    st.success("Estado: PROGRAMADA")

                    st.link_button(
                        "Acceder a la sesión",
                        sesion["enlace"]
                    )

                    if st.button(
                        "Cancelar sesión",
                        key=f"cancelar_{sesion['id']}"
                    ):

                        cancelar_sesion(sesion["id"])
                        st.rerun()

                # SESIÓN CANCELADA

                elif sesion["estado"] == "CANCELADA":

                    st.error("Estado: CANCELADA")

                    st.warning(
                        "Esta sesión no debe generar "
                        "ausencias ni contar en el cálculo "
                        "de asistencia."
                    )

                    st.button(
                        "Acceso no disponible",
                        disabled=True,
                        key=f"bloqueada_{sesion['id']}"
                    )

                    reemplazo = next(
                        (
                            item for item in sesiones
                            if item.get("sesion_original_id")
                            == sesion["id"]
                        ),
                        None
                    )

                    if reemplazo:

                        st.info(
                            "Esta sesión ya fue reprogramada."
                        )

                        st.caption(
                            f"Nueva sesión: {reemplazo['id']}"
                        )

                    else:

                        with st.expander("Reprogramar sesión"):

                            with st.form(
                                f"reprogramar_{sesion['id']}"
                            ):

                                nueva_fecha = st.date_input(
                                    "Nueva fecha",
                                    value=horario_sede.date()
                                )

                                nueva_hora = st.time_input(
                                    "Nueva hora",
                                    value=horario_sede.time()
                                )

                                nuevo_enlace = st.text_input(
                                    "Enlace de videoconferencia",
                                    value=sesion["enlace"]
                                )

                                confirmar = st.form_submit_button(
                                    "Confirmar reprogramación"
                                )

                                if confirmar:

                                    try:

                                        reprogramar_sesion(
                                            sesion["id"],
                                            datetime.combine(
                                                nueva_fecha,
                                                nueva_hora
                                            ),
                                            nuevo_enlace
                                        )

                                        st.rerun()

                                    except ValueError as error:

                                        st.error(str(error))

                # SESIÓN CELEBRADA

                else:

                    st.info("Estado: CELEBRADA")
