"""Componentes y utilidades compartidas por los widgets de escritorio."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDoubleSpinBox, QFrame, QLabel, QVBoxLayout


def money_spin(maximum: float = 10_000_000, value: float = 0) -> QDoubleSpinBox:
    """Crea un control monetario consistente."""
    control = QDoubleSpinBox()
    control.setRange(0, maximum)
    control.setDecimals(2)
    control.setValue(value)
    control.setSingleStep(100)
    control.setSuffix(" €")
    control.setGroupSeparatorShown(True)
    return control


class MetricCard(QFrame):
    """Tarjeta compacta para una métrica del dashboard."""

    def __init__(self, titulo: str, valor: str) -> None:
        super().__init__()
        self.setObjectName("card")
        layout = QVBoxLayout(self)
        etiqueta = QLabel(titulo)
        etiqueta.setObjectName("cardTitle")
        dato = QLabel(valor)
        dato.setObjectName("cardValue")
        dato.setWordWrap(True)
        layout.addWidget(etiqueta)
        layout.addWidget(dato)
        layout.addStretch()
        self.setMinimumHeight(115)


def result_label(texto: str = "Completa los datos para calcular.") -> QLabel:
    """Crea un panel para resultados calculados."""
    etiqueta = QLabel(texto)
    etiqueta.setObjectName("result")
    etiqueta.setWordWrap(True)
    etiqueta.setAlignment(Qt.AlignmentFlag.AlignTop)
    return etiqueta
