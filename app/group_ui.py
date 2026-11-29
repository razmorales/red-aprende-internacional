"""Pantalla de gestión de grupos; delega reglas al módulo de Fabián."""
import json
import os
from app import groups, courses

def habilitados(db, course_id):
    """Registro de habilitaciones por curso, configurado fuera de la UI.
    No equivale a una autorización de negocio: sin configuración, falla cerrado.
    """
    raw = json.loads(os.environ.get("RAI_TEACHER_COURSES", "{}"))
    if not isinstance(raw, dict):
        raise ValueError("Configuración docente inválida.")
    ids = raw.get(course_id, [])
    if not isinstance(ids, list) or not all(isinstance(x, str) for x in ids):
        raise ValueError("Configuración docente inválida.")
    return [dict(r) for r in db.execute(
        "SELECT id,username FROM users WHERE role='teacher' AND active=1 ORDER BY username"
    ) if r["id"] in ids]

def crear(db, actor, course_id, name, teacher_id, capacity):
    country = actor.get("country")
    groups.coordinator(actor, country)
    if country not in groups.SEDES:
        raise groups.GroupError("País no válido.")
    return groups.create(db, actor, course_id, name, country,
        groups.SEDES[country][0], teacher_id, capacity,
        teacher_is_enabled=lambda cid, tid: any(
            x["id"] == tid for x in habilitados(db, cid)))

def mostrar(st, db, actor):
    groups.identity(actor)
    role = actor["role"]
    if role not in ("country_coordinator", "international_director"):
        return
    st.subheader("Gestión de grupos")
    if role == "country_coordinator":
        country = actor.get("country")
        if country not in groups.SEDES:
            st.error("País de coordinación no válido.")
            return
        site, zone, currency = groups.SEDES[country]
        st.caption(f"País: {country} | Sede: {site} | Zona: {zone} | Moneda: {currency}")
        catalog = {c["id"]: c["name"] for c in courses.list_courses(db, actor)
                   if c["status"] == "published"}
        if catalog:
            cid = st.selectbox("Curso publicado", list(catalog),
                               format_func=catalog.get, key="group_course")
            teachers = {t["id"]: t["username"] for t in habilitados(db, cid)}
            if not teachers:
                st.warning("No hay docentes habilitados para este curso. Solicita la configuración al responsable.")
            with st.form("create_group"):
                name = st.text_input("Nombre del grupo")
                tid = st.selectbox("Docente habilitado", list(teachers),
                                   format_func=teachers.get, index=None)
                capacity = st.number_input("Cupo inicial", min_value=1, value=10, step=1)
                if st.form_submit_button("Crear grupo en borrador", disabled=not teachers):
                    try:
                        item = crear(db, actor, cid, name, tid or "", int(capacity))
                        st.success("Grupo creado en borrador: " + item["name"])
                    except (ValueError, PermissionError) as exc:
                        st.error(str(exc))
        else:
            st.info("No hay cursos publicados.")
    items = [g for g in groups.list_groups(db, actor) if g["status"] == "draft"]
    if not items:
        st.info("No hay grupos en borrador disponibles.")
    for g in items:
        with st.container(border=True):
            st.write(g["name"] + " · Borrador")
            st.caption(g["site_id"] + " · " + g["currency"])
            if role == "international_director":
                with st.form("price_" + g["id"]):
                    amount = st.text_input("Precio ficticio (" + g["currency"] + ")",
                        value="" if g["price_minor"] is None else f'{g["price_minor"]/100:.2f}')
                    if st.form_submit_button("Fijar precio"):
                        try:
                            groups.set_price(db, actor, g["id"], amount)
                            st.success("Precio guardado.")
                        except (ValueError, PermissionError) as exc:
                            st.error(str(exc))
            else:
                if g["price_minor"] is None:
                    st.warning("Dirección Internacional debe fijar el precio antes de abrir.")
                else:
                    st.write(f'Precio ficticio: {g["price_minor"]/100:.2f} {g["currency"]}')
                with st.form("open_" + g["id"]):
                    confirm = st.checkbox("Confirmo apertura y bloqueo de criterios académicos")
                    if st.form_submit_button("Abrir inscripciones"):
                        try:
                            if not confirm:
                                raise ValueError("Confirma la apertura antes de continuar.")
                            groups.open_enrollment(db, actor, g["id"])
                            st.success("Inscripciones abiertas.")
                        except (ValueError, PermissionError) as exc:
                            st.error(str(exc))
