# Reglas de desarrollo

Estas reglas son obligatorias para todo cambio futuro en Proyecto Ficus.

1. No romper funciones existentes.
2. No eliminar la versión antigua de Streamlit.
3. Mantener PySide6 como aplicación principal para el usuario final.
4. Todo módulo debe tener su lógica separada en `core` o en un servicio de dominio.
5. Todo cálculo importante debe tener tests automatizados.
6. Toda función nueva debe quedar documentada.
7. El usuario final no debe necesitar una consola.
8. La aplicación debe poder abrirse con doble clic.

## Criterios de implementación

- Reutilizar modelos, repositorios y motores existentes antes de duplicar lógica.
- Validar entradas en los límites del sistema y mostrar errores comprensibles.
- Mantener los datos locales y no enviarlos a servicios externos sin permiso.
- Preservar bases existentes mediante migraciones explícitas y verificables.
- Separar datos observados, datos introducidos, estimaciones e inferencias.
- No ocultar incertidumbre detrás de scores o recomendaciones categóricas.
- Mantener los exportadores independientes de la interfaz.

## Definición de terminado

Un cambio solo está terminado cuando el flujo solicitado funciona, los tests
relevantes pasan, la aplicación arranca, la documentación está actualizada y el
ejecutable o el procedimiento de construcción ha sido verificado. Las funciones
visibles deben poder utilizarse sin terminal.

