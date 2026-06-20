"""Inspección segura y extracción reconocible del Excel Atlas."""

from dataclasses import dataclass, field
from pathlib import Path
import re

from openpyxl import load_workbook


@dataclass
class ResultadoImportacion:
    archivo: str
    hojas: list[str]
    perfil: dict = field(default_factory=dict)
    inmuebles: list[dict] = field(default_factory=list)
    ayudas: list[dict] = field(default_factory=list)
    errores: list[str] = field(default_factory=list)


def _normalizar(valor) -> str:
    return re.sub(r"\s+", " ", str(valor or "").strip().lower())


def inspeccionar_excel(ruta: str | Path) -> ResultadoImportacion:
    """Lista hojas y extrae datos reconocibles sin escribir en SQLite."""
    path=Path(ruta)
    if not path.exists() or path.suffix.lower() != ".xlsx":
        raise ValueError("Selecciona un archivo .xlsx existente.")
    try: wb=load_workbook(path, data_only=True, read_only=True)
    except Exception as error: raise ValueError(f"No se pudo leer el Excel: {error}") from error
    resultado=ResultadoImportacion(str(path), list(wb.sheetnames))
    if "01_Perfil_Financiero" in wb.sheetnames:
        mapa={"edad":"edad", "ingreso neto mensual":"ingreso_neto_mensual", "salario bruto anual":"bruto_anual",
              "tipo contrato":"tipo_contrato", "antigüedad":"antiguedad_anos", "ahorro disponible":"ahorro_disponible",
              "gastos fijos mensuales":"gastos_fijos", "capacidad ahorro mensual":"capacidad_ahorro_mensual",
              "deudas":"deudas", "patrimonio neto":"patrimonio_neto", "objetivo principal":"objetivo_principal"}
        ws=wb["01_Perfil_Financiero"]
        for row in ws.iter_rows(min_col=1,max_col=2,values_only=True):
            clave=mapa.get(_normalizar(row[0]))
            if clave and row[1] is not None: resultado.perfil[clave]=row[1]
    else: resultado.errores.append("No se encontró 01_Perfil_Financiero")
    if "04_Inmuebles" in wb.sheetnames:
        ws=wb["04_Inmuebles"]
        for row in ws.iter_rows(min_row=4, max_col=13, values_only=True):
            if not any(row): continue
            nombre=str(row[2] or "Inmueble importado").split("/")[0].strip()
            resultado.inmuebles.append({"nombre": nombre, "localidad": str(row[3] or ""),
                "tipo": str(row[4] or "Vivienda"), "precio_anuncio": float(row[5] or 0),
                "metros": float(row[6] or 0), "habitaciones": int(row[7] or 0),
                "banos": int(row[8] or 0), "estado": str(row[9] or "Por revisar"),
                "score_total": float(row[10] or 0), "precio_objetivo": float(row[11] or 0),
                "decision": str(row[12] or "Pendiente"), "version_analisis": "Atlas v2"})
    if "07_Ayudas_Fiscalidad" in wb.sheetnames:
        ws=wb["07_Ayudas_Fiscalidad"]
        for row in ws.iter_rows(min_row=4,max_col=7,values_only=True):
            if row[0]: resultado.ayudas.append({"nombre": str(row[0]), "requisitos": str(row[2] or ""),
                "beneficio": str(row[4] or ""), "estado": str(row[5] or "Pendiente"),
                "link_oficial": str(row[6] or "")})
    wb.close()
    return resultado
