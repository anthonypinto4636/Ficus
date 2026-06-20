# Análisis funcional de Plan de Vida Atlas v2

## Libro analizado

`Plan_de_Vida_Atlas_v2.xlsx` contiene 15 hojas, 194 fórmulas, dos tablas y tres
gráficos. Las relaciones principales enlazan perfil, presupuesto, hipoteca,
dashboard e Investment Score. Ficus no importa fórmulas como lógica de negocio:
las traduce a motores Python verificables.

## Equivalencias implementadas en v0.6

| Atlas | Proyecto Ficus |
|---|---|
| Dashboard | Dashboard SQLite con métricas, oportunidad, acción y alertas. |
| Perfil financiero | Perfil avanzado persistente y diagnóstico calculado. |
| Presupuesto mensual | Motor y formulario con desviación, ratio y objetivo de entrada. |
| Hipoteca | Comparación nativa de 27 escenarios y recomendación prudente. |
| Inmuebles / Ficha Cameno | Modelo ampliado, formulario Atlas y ficha seleccionable. |
| Investment Score | Score v2 de nueve bloques y acción normalizada. |
| Ayudas / Fiscalidad | Catálogo persistente inicial e importación deduplicada. |
| Plan 2045 | Tabla anual 2026-2045 generada y persistente. |
| Checklists | Compra e hipoteca con estado persistente. |
| Documentos / Fuentes | Campos documentales y auditoría de importación inicial. |

## Importación reconocida

La versión actual extrae datos de `01_Perfil_Financiero`, `04_Inmuebles` y
`07_Ayudas_Fiscalidad`. Siempre lista todas las hojas, muestra la
previsualización y exige confirmación. No sustituye inmuebles o ayudas con el
mismo nombre.

## Pendiente de fases posteriores

- Trabajo remoto y vida internacional como módulos de escenarios propios.
- Hostal/emprendimiento y pipeline de oportunidades.
- Repositorio documental con adjuntos.
- Importación detallada de presupuesto histórico y fuentes.
- PDF de ficha de inmueble.
- Lector de anuncios desde URL.
