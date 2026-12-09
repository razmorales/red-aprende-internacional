"""Consulta de estudiantes y mantenimiento explícito de habilitaciones."""
from app import courses, user_directory


def show(st, db, actor):
    st.subheader('Directorio de participantes y docentes')
    # El mismo control se aplica en las funciones de servicio.
    students_tab, teachers_tab = st.tabs(['Estudiantes activos', 'Habilitación docente'])
    with students_tab:
        query = st.text_input('Buscar estudiante por nombre de usuario o identificador')
        students = user_directory.list_active_students(db, actor, query)
        st.dataframe(students, hide_index=True)
        st.caption('Solo cuentas de estudiante existentes y activas. La residencia no limita participar en otro país.')
    with teachers_tab:
        catalog = {c['id']: c['name'] for c in courses.list_courses(db, actor)}
        if not catalog:
            st.info('No hay cursos registrados.')
            return
        course_id = st.selectbox('Curso para consultar habilitaciones', list(catalog), format_func=catalog.get)
        st.write('Docentes activos y habilitados para este curso')
        st.dataframe(user_directory.list_enabled_teachers(db, actor, course_id), hide_index=True)
        if actor['role'] == 'international_director':
            teachers = {t['id']: t['username'] for t in user_directory.list_active_teachers(db, actor)}
            if not teachers:
                st.info('No hay cuentas docentes activas.')
                return
            st.caption('Dirección mantiene las habilitaciones por curso. Una revocación bloquea nuevas asignaciones y capturas del docente.')
            teacher_id = st.selectbox('Cuenta docente activa', list(teachers), format_func=teachers.get)
            with st.form('teacher_course_authorization'):
                enabled = st.checkbox('Habilitado para impartir el curso',
                                      value=user_directory.teacher_is_enabled(db, course_id, teacher_id),
                                      key='teacher_enabled_' + course_id + '_' + teacher_id)
                if st.form_submit_button('Guardar habilitación'):
                    user_directory.set_teacher_enabled(db, actor, course_id, teacher_id, enabled)
                    st.success('Habilitación registrada. Actualiza la consulta para ver el estado.')
