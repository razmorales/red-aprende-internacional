# Presentación de la aplicación para la clienta

Se renovó el acceso con los colores azul marino y turquesa de Red Aprende Internacional. Las pantallas muestran perfiles y estados en español, un solo acceso a sesiones y nombres comprensibles para los grupos. La constancia se consulta mediante una tarjeta y conserva su descarga en PDF.

El antiguo curso de demostración se muestra como «Programa de formación internacional». Los nombres de integrantes permanecen en los créditos y en el historial de desarrollo, pero se retiran de las etiquetas del producto. Los nombres históricos se traducen únicamente al presentar la información; se conservan los identificadores, registros y datos de auditoría. El registro inicial reconoce tanto el nombre anterior como el nuevo para evitar duplicados.

## Comprobación

- Regresión local: 148 pruebas descubiertas, 143 aprobadas y cinco omitidas por requerir PostgreSQL. Salida completa en [pruebas.txt](pruebas.txt).
- El recorrido integrado conserva el identificador del estudiante aunque el selector muestre un nombre legible.
- Revisión visual del acceso, inicio, cursos y grupos con datos ficticios locales.
- Las reglas de inscripción, pago simulado, permisos, asistencia y aprobación no cambian.

Las evidencias anteriores a este ajuste conservan los nombres visibles de su fecha de ejecución. El diseño de la constancia continúa sujeto a la aprobación de la clienta.

## Integración y publicación

El [PR #10](https://github.com/razmorales/red-aprende-internacional/pull/10) quedó integrado. La [revisión automática](https://github.com/razmorales/red-aprende-internacional/actions/runs/47525548431) aprobó 144 pruebas de PostgreSQL, las dos pruebas de carga y el respaldo y restauración en bases aisladas. Véase [el resumen](postgresql.json).

Se inició sesión en la aplicación publicada y se comprobó el curso «Programa de formación internacional», el estado «Publicado» y el perfil «Estudiante». Al terminar se cerró la sesión. Las capturas de esta carpeta distinguen el acceso local de la comprobación pública del catálogo.

`main` y `develop` contienen la mejora. Se sincronizó, sin forzar ni reescribir historial, `feature/despliegue-postgresql-fabian`, que sigue siendo la rama configurada en Streamlit. La dirección pública y los secretos de conexión no se modificaron.
