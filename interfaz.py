
import streamlit as st
from datetime import datetime, date, time
from app.academic_ui import require_login
from app.estilos import aplicar_estilos
from app.recorrido import mostrar_recorrido
from app.horarios import obtener_horarios

st.set_page_config(
    page_title="Red Aprende Internacional",
    page_icon="🌐",
    layout="wide"
)

aplicar_estilos()
actor = require_login(st)

with st.sidebar:
    st.title("RAI")
    st.write("Red Aprende Internacional")

    st.divider()

    pagina = st.radio(
        "Menú de navegación",
        [
            "Inicio",
            "Cursos",
            "Grupos",
            "Inscripciones",
            "Sesiones vinculadas",
            "Académico",
            "Constancias",
            *(["Usuarios y habilitaciones"] if actor["role"] in
              ("international_director", "country_coordinator", "site_admin") else [])
        ],
        format_func=lambda value: "Sesiones" if value == "Sesiones vinculadas" else value
    )

    st.divider()
    st.caption("México · Colombia · España")
    st.caption("Demostración con pagos simulados")


if pagina == "Inicio":

    st.markdown("""
        <div class="encabezado">
            <h2 style="color:white!important;">
                Red Aprende Internacional
            </h2>
            <p>Plataforma de gestión de capacitación</p>
            México · Colombia · España
        </div>
    """, unsafe_allow_html=True)

    st.caption("Versión de demostración · Datos ficticios · Pagos simulados")

    st.subheader("Sedes internacionales")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="tarjeta">
            🇲🇽 <b>México</b>
            <p>Ciudad de México</p>
            America/Mexico_City
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="tarjeta">
            🇨🇴 <b>Colombia</b>
            <p>Bogotá</p>
            America/Bogota
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="tarjeta">
            🇪🇸 <b>España</b>
            <p>Madrid</p>
            Europe/Madrid
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Recorrido del estudiante")

    st.write(
        "Cursos → Grupos → Inscripción → Pago simulado "
        "→ Sesiones → Evaluación → Constancia"
    )

elif pagina == "Sesiones":

    mostrar_recorrido('Sesiones vinculadas', actor)

else:
    mostrar_recorrido(pagina, actor)

with st.expander('Información del piloto'):
    from app.version import current_commit
    st.caption('Versión ejecutada: ' + current_commit())
    st.caption('Alojamiento gratuito · Datos ficticios · Pagos simulados')
