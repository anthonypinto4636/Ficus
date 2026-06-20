"""Exportación básica de informes en formato PDF."""

from collections.abc import Iterable
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen.canvas import Canvas


def exportar_pdf(titulo: str, lineas: Iterable[str], destino: str | Path) -> Path:
    """Crea un PDF sencillo con un título y varias líneas de texto."""
    ruta = Path(destino)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    canvas = Canvas(str(ruta), pagesize=A4)
    _, alto = A4
    canvas.setTitle(titulo)
    canvas.setFont("Helvetica-Bold", 16)
    canvas.drawString(50, alto - 60, titulo)
    canvas.setFont("Helvetica", 10)
    posicion_y = alto - 90
    for linea in lineas:
        canvas.drawString(50, posicion_y, str(linea))
        posicion_y -= 16
    canvas.save()
    return ruta

