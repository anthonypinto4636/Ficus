# Arquitectura general

Proyecto Ficus utiliza una arquitectura modular para separar presentación,
reglas patrimoniales, persistencia y exportación.

## Componentes

### Aplicación de escritorio PySide6

Interfaz principal para el usuario final. Debe abrirse con doble clic, validar
entradas y presentar resultados sin contener fórmulas financieras ni consultas
SQL directas. La interfaz Streamlit se conserva como compatibilidad histórica.

### Core financiero

Gestiona perfil, presupuesto, ahorro, liquidez, patrimonio neto y proyecciones
generales. Sus funciones deben ser independientes de PySide6 y SQLite.

### Core hipotecario

Calcula financiación, entrada, cuota, intereses, esfuerzo, colchón y escenarios
de deuda. Debe expresar claramente tasas, plazos y supuestos.

### Core de rentabilidad

Calcula inversión total, gastos, cashflow y rentabilidad bruta y neta. Debe
distinguir estimaciones antes y después de financiación e impuestos.

### Investment Engine

Combina indicadores cuantitativos y cualitativos. Debe evaluar las cinco
dimensiones de decisión, explicar cada bloque y concluir con una acción válida.

### Base de datos SQLite

Persistencia local mediante SQLAlchemy. Los modelos y repositorios aíslan a las
interfaces del esquema físico. Las migraciones futuras deben preservar datos.

### Exportación Excel y PDF

Produce documentos legibles y trazables a partir de datos validados. La lógica
de exportación no debe recalcular resultados de negocio.

### Futuro módulo de IA

Ayudará a resumir, detectar incoherencias y explicar escenarios. No sustituirá
los motores deterministas ni tomará decisiones irreversibles. Sus respuestas
deberán identificar fuentes, incertidumbre y límites.

### Futuro lector de anuncios inmobiliarios

Extraerá información desde URL o contenido autorizado, conservará la fuente y
fecha, distinguirá datos publicados de inferencias y solicitará confirmación
antes de guardarlos.

### Importador Excel Atlas

`app/core/excel_importer.py` inspecciona libros `.xlsx` sin escribir datos y
produce una estructura de previsualización con hojas, perfil, inmuebles, ayudas
y errores. La interfaz solicita confirmación explícita; después, los
repositorios deduplican registros y escriben una auditoría en
`importaciones_log`. Las fórmulas de Atlas sirven como referencia funcional,
pero los cálculos de Ficus se ejecutan en motores Python testeados.

### Dominio patrimonial persistente

SQLite incorpora perfil patrimonial, presupuesto mensual, plan anual,
checklists, ayudas ampliadas e historial de importaciones. Las ampliaciones de
tablas existentes son aditivas para preservar bases anteriores.

## Flujo de dependencias

```text
PySide6 / Streamlit
        |
        v
Servicios y repositorios ----> Exportadores
        |
        +----> Core financiero e Investment Engine
        |
        +----> SQLAlchemy ----> SQLite

Excel Atlas ----> Inspección core ----> Previsualización ----> Confirmación ----> Repositorios
```

Las capas `core` no deben importar interfaces gráficas. Los widgets no deben
duplicar cálculos existentes ni gestionar sesiones SQLAlchemy directamente.
