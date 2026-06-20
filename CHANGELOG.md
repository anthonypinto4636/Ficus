# Changelog

Todos los cambios relevantes de Proyecto Ficus se documentarán aquí.

## [0.6.0] - 2026-06-19

### Añadido

- Perfil financiero avanzado y presupuesto persistentes.
- Dashboard patrimonial conectado a SQLite.
- Comparador de 27 escenarios hipotecarios.
- Campos Atlas y ficha integral de inmuebles.
- Investment Score v2 con fortalezas, debilidades y acción recomendada.
- Plan anual 2026-2045, ayudas y checklists persistentes.
- Importador seguro de Excel Atlas con previsualización, confirmación y auditoría.
- Cinco pruebas nuevas para los motores v0.6 y el importador.

### Conservado

- Aplicación principal PySide6, interfaz Streamlit y datos SQLite existentes.

## v0.3 - Documentación estratégica inicial - 2026-06-19

### Añadido

- Índice maestro de especificaciones en `docs/specs/`.
- Visión, filosofía y principios de decisión patrimonial.
- Arquitectura general y roadmap de producto hasta v1.0.
- Roles, reglas de desarrollo y glosario común.
- Enlace a las especificaciones desde el README.

## [0.3.0] - 2026-06-19

### Añadido

- Aplicación de escritorio PySide6 compatible con la versión Streamlit.
- Dashboard, inmuebles, hipotecas, rentabilidad, Investment Score y ajustes.
- Almacenamiento persistente `ficus.sqlite` adaptado a PyInstaller.
- Icono de aplicación y construcción automatizada con `build_exe.py`.
- Ejecutable Windows sin consola para apertura con doble clic.

## [0.2.0] - 2026-06-19

### Añadido

- CRUD y validación de inmuebles con SQLite, SQLAlchemy y Pydantic.
- Simuladores funcionales de hipoteca y rentabilidad.
- Investment Score ponderado y asignable a inmuebles.
- Comparador, datos demo y exportación Excel formateada.
- Dashboard con el perfil financiero base.

## [0.1.0] - 2026-06-19

### Añadido

- Arquitectura modular inicial.
- Dashboard básico en Streamlit.
- Modelos iniciales con SQLAlchemy.
- Cálculos mínimos de hipoteca, rentabilidad e Investment Score.
- Exportadores base para Excel y PDF.
- Documentación funcional y técnica inicial.
- Pruebas unitarias mínimas.
