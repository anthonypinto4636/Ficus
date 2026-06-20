# Proyecto Ficus

Aplicación local para gestión patrimonial y análisis inmobiliario. Incluye una
aplicación de escritorio para Windows y conserva la interfaz Streamlit anterior.

La visión, los principios de decisión y las reglas de evolución del producto se
encuentran en el [índice maestro de especificaciones](docs/specs/00_indice_maestro.md).

## Modo usuario final

1. Abra la carpeta `dist`.
2. Haga doble clic en `ProyectoFicus.exe`.
3. La primera apertura puede tardar unos segundos mientras Windows prepara la aplicación.

No es necesario abrir una terminal, instalar Python ni instalar dependencias.
Los datos se guardan localmente en `dist/data/ficus.sqlite`, junto al ejecutable.
Para conservar los datos al mover la aplicación, traslade juntos
`ProyectoFicus.exe` y la carpeta `data`.

La aplicación permite:

- Mantener un perfil financiero y presupuesto persistentes.
- Registrar inmuebles y consultar su ficha patrimonial completa.
- Comparar 27 escenarios de financiación, plazo e interés.
- Estimar rentabilidad bruta, neta y cashflow.
- Calcular Investment Score v2 con fortalezas y riesgos.
- Consultar ayudas, checklists y el Plan 2045.
- Importar datos reconocibles desde Excel Atlas sin sobrescritura automática.

## Importar Excel Atlas

Abra **Importar Excel Atlas**, seleccione `Plan_de_Vida_Atlas_v2.xlsx` y revise
la previsualización. La inspección inicial no escribe en SQLite. Solo después de
confirmar se actualizan los campos de perfil reconocidos y se añaden inmuebles
y ayudas cuyos nombres todavía no existan. Los errores quedan registrados en
la tabla `importaciones_log`.

La versión v0.6 reconoce las hojas `01_Perfil_Financiero`, `04_Inmuebles` y
`07_Ayudas_Fiscalidad`. Las demás hojas se listan para trazabilidad y sus
módulos equivalentes se desarrollan de forma nativa en Ficus.

## Modo desarrollador

Requiere Python 3.11 o superior.

```powershell
cd "Proyecto Ficus"
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app/main_desktop.py
```

En desarrollo, SQLite utiliza `app/data/ficus.sqlite`.

### Interfaz Streamlit compatible

```powershell
streamlit run app/main.py
```

## Construir el ejecutable

La forma recomendada es:

```powershell
python build_exe.py
```

El script ejecuta una construcción equivalente a:

```powershell
pyinstaller --onefile --windowed --name "ProyectoFicus" app/main_desktop.py
```

Además configura la ruta del proyecto, incluye `assets/icon.ico` y genera
`dist/ProyectoFicus.exe` sin consola.

## Tests

```powershell
pytest
```

Las pruebas cubren los motores financieros, perfil, presupuesto, escenarios,
Score v2 e importación Excel. La interfaz PySide6 se valida con
una comprobación de arranque fuera de pantalla durante el desarrollo.
