"""Exportación de la cartera inmobiliaria a Excel."""

from collections.abc import Mapping, Sequence
from io import BytesIO
from pathlib import Path
from typing import Any

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter


CAMPOS_INMUEBLES = (
    "id", "nombre", "link", "localidad", "provincia", "tipo", "precio_anuncio",
    "precio_objetivo", "precio_maximo", "metros", "habitaciones", "banos", "estado",
    "calefaccion", "reforma_estimada", "ibi_anual", "comunidad_mensual", "seguro_anual",
    "alquiler_estimado_mensual", "suministros_estimados_mensual", "score_total", "decision",
    "observaciones", "fecha_creacion",
)
MONEDAS = {"precio_anuncio", "precio_objetivo", "precio_maximo", "reforma_estimada", "ibi_anual",
           "comunidad_mensual", "seguro_anual", "alquiler_estimado_mensual",
           "suministros_estimados_mensual"}


def _valor(item: Any, campo: str) -> Any:
    return item.get(campo) if isinstance(item, Mapping) else getattr(item, campo, None)


def _crear_libro(inmuebles: Sequence[Any]) -> Workbook:
    libro = Workbook()
    hoja = libro.active
    hoja.title = "Inmuebles"
    hoja.append([campo.replace("_", " ").title() for campo in CAMPOS_INMUEBLES])
    for celda in hoja[1]:
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill("solid", fgColor="2F6B4F")
    for inmueble in inmuebles:
        hoja.append([_valor(inmueble, campo) for campo in CAMPOS_INMUEBLES])
    for indice, campo in enumerate(CAMPOS_INMUEBLES, start=1):
        letra = get_column_letter(indice)
        hoja.column_dimensions[letra].width = min(max(len(campo) + 3, 12), 35)
        if campo in MONEDAS:
            for celda in hoja[letra][1:]:
                celda.number_format = '#,##0.00 [$€-es-ES]'
        if campo == "score_total":
            for celda in hoja[letra][1:]:
                celda.number_format = "0.00"
    hoja.freeze_panes = "A2"
    hoja.auto_filter.ref = hoja.dimensions
    return libro


def exportar_inmuebles_excel(inmuebles: Sequence[Any], path: str | Path) -> Path:
    """Guarda inmuebles con formato, filtros y cabecera congelada."""
    destino = Path(path)
    destino.parent.mkdir(parents=True, exist_ok=True)
    _crear_libro(inmuebles).save(destino)
    return destino


def inmuebles_excel_bytes(inmuebles: Sequence[Any]) -> bytes:
    """Genera el Excel en memoria para descargarlo desde Streamlit."""
    contenido = BytesIO()
    _crear_libro(inmuebles).save(contenido)
    return contenido.getvalue()


def exportar_excel(datos: Sequence[Mapping[str, Any]], destino: str | Path) -> Path:
    """Mantiene la función genérica de la arquitectura inicial."""
    return exportar_inmuebles_excel(datos, destino)
