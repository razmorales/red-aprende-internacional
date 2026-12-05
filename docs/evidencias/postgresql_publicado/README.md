# Aplicación publicada · registro de comprobación

- URL: https://red-aprende-internacional-3bp8eub5w7ldjecb8duslw.streamlit.app/
- Rama configurada: `feature/despliegue-postgresql-fabian`.
- Entrada: `streamlit_app.py`; Python 3.12; PostgreSQL obligatorio mediante configuración privada.
- Comprobación independiente del 5 de diciembre de 2026: la pantalla de inicio de sesión carga con Usuario, Contraseña y Entrar, sin error de conexión visible.

Además se comprobó el acceso de estudiante_a, una inscripción confirmada existente con pago simulado de 350.00 COP, la consulta de constancias sin elegibilidad y el cierre de sesión. [Alcance exacto de la comprobación](../revision_2026-12-05/README.md).

Estos resultados prueban el arranque y las consultas observadas. **No basta para declarar validados T1–T4 en la nube, la persistencia después de reiniciar, el rendimiento público o la aceptación final.** Esas verificaciones siguen pendientes de evidencia independiente. Fabián informó conexión a Neon y persistencia; deben separarse su reporte y la repetición de integración.

Al incorporar cada comprobación registrar fecha, versión, rol, datos ficticios, pasos, esperado, observado y captura o salida. No incluir contraseñas, secretos ni cadenas de conexión. No realizar cargas destructivas sobre el piloto compartido.
