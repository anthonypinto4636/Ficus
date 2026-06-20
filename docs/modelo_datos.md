# Modelo de datos

Los modelos de Proyecto Ficus son:

- **Usuario**: titular del perfil patrimonial.
- **Inmueble**: oportunidad o activo con ubicación, características, precios,
  costes, alquiler estimado, score, decisión, observaciones y fecha de alta.
- **Hipoteca**: préstamo vinculado uno a uno con un inmueble.
- **Ayuda**: subvención o programa asociado opcionalmente a un país.
- **Decision**: registro justificable de una decisión patrimonial.
- **Pais**: catálogo territorial para reglas y activos.
- **Objetivo**: meta financiera vinculada a un usuario.

`repository.py` valida las altas y actualizaciones de inmuebles mediante
`InmuebleData` de Pydantic. La interfaz utiliza ese repositorio y no abre
sesiones SQLAlchemy directamente.

La migración actual es aditiva y adecuada para la transición desde Fase 0. Una
fase posterior incorporará Alembic, monedas, auditoría y relaciones históricas.

