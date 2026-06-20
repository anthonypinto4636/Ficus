# Arquitectura

Proyecto Ficus mantiene una aplicación modular con dependencias dirigidas:

- `app/main_desktop.py`: entrada principal de escritorio PySide6.
- `app/ui_desktop`: ventana, navegación y widgets de escritorio.
- `app/main.py` y `app/ui`: interfaz Streamlit conservada por compatibilidad.
- `app/core`: cálculos puros de hipoteca, rentabilidad y score.
- `app/db/models.py`: entidades SQLAlchemy.
- `app/db/repository.py`: validación Pydantic, CRUD y datos demo.
- `app/db/database.py`: motor, sesiones y migración aditiva de Fase 0.
- `app/exporters`: generación de Excel y PDF.
- `app/config`: configuración YAML versionada.
- `app/data`: base `ficus.sqlite` en desarrollo, excluida del control de versiones.
- `tests`: pruebas unitarias con pytest.

El flujo habitual es `ui_desktop -> core/repository -> database`. Mantener los cálculos
fuera de Streamlit permite probarlos y reutilizarlos en futuras interfaces.
`init_db()` crea tablas nuevas y añade campos de inmuebles ausentes sin borrar
datos existentes.

Cuando se ejecuta con PyInstaller, `sys.frozen` dirige la base de datos a
`dist/data/ficus.sqlite`. Así los datos sobreviven al cierre del ejecutable
`--onefile` y nunca se escriben en su directorio temporal de extracción.
