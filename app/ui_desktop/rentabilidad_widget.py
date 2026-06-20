"""Calculadora visual de rentabilidad inmobiliaria."""

from PySide6.QtWidgets import QFormLayout, QGroupBox, QHBoxLayout, QPushButton, QWidget

from app.core.rentabilidad import (
    cashflow_mensual, gastos_anuales, rentabilidad_bruta, rentabilidad_neta,
)
from app.ui_desktop.common import money_spin, result_label


class RentabilidadWidget(QWidget):
    """Calcula retorno bruto, neto aproximado y flujo mensual."""

    def __init__(self) -> None:
        super().__init__()
        layout = QHBoxLayout(self)
        formulario = QGroupBox("Datos de alquiler")
        campos = QFormLayout(formulario)
        self.precio = money_spin(value=50_000)
        self.alquiler = money_spin(value=600)
        self.cuota = money_spin(value=220)
        self.comunidad = money_spin(value=40)
        self.ibi = money_spin(value=300)
        self.seguro = money_spin(value=240)
        self.mantenimiento = money_spin(value=600)
        self.suministros = money_spin(value=0)
        for etiqueta, control in (
            ("Precio compra", self.precio), ("Alquiler mensual", self.alquiler),
            ("Cuota hipoteca", self.cuota), ("Comunidad mensual", self.comunidad),
            ("IBI anual", self.ibi), ("Seguro anual", self.seguro),
            ("Mantenimiento anual", self.mantenimiento), ("Suministros mensuales", self.suministros),
        ):
            campos.addRow(etiqueta, control)
        boton = QPushButton("Calcular rentabilidad")
        boton.setObjectName("primary")
        boton.clicked.connect(self.calcular)
        campos.addRow(boton)
        self.resultado = result_label()
        layout.addWidget(formulario, 1)
        layout.addWidget(self.resultado, 1)
        self.calcular()

    def calcular(self) -> None:
        """Ejecuta los cálculos sobre los valores del formulario."""
        anual = self.alquiler.value() * 12
        gastos = gastos_anuales(self.ibi.value(), self.comunidad.value(), self.seguro.value(),
                                self.mantenimiento.value(), self.suministros.value())
        bruta = rentabilidad_bruta(anual, self.precio.value())
        neta = rentabilidad_neta(anual, gastos, self.precio.value())
        flujo = cashflow_mensual(self.alquiler.value(), self.cuota.value(), self.comunidad.value(),
                                 self.suministros.value(), self.mantenimiento.value() / 12)
        self.resultado.setText(
            "<h2>Resultado estimado</h2>"
            f"<p><b>Rentabilidad bruta:</b> {bruta:.2f} %</p>"
            f"<p><b>Rentabilidad neta aproximada:</b> {neta:.2f} %</p>"
            f"<p><b>Cashflow mensual:</b> {flujo:,.2f} €</p>"
            f"<p><b>Gastos recurrentes anuales:</b> {gastos:,.2f} €</p>"
            "<p>Estimación antes de impuestos sobre el alquiler y periodos de vacancia.</p>"
        )
