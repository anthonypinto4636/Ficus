"""Calculadora y comparador de escenarios hipotecarios."""

from PySide6.QtWidgets import QDoubleSpinBox,QFormLayout,QGroupBox,QHBoxLayout,QPushButton,QTableWidget,QTableWidgetItem,QVBoxLayout,QWidget
from app.core.hipotecas import comparar_escenarios
from app.ui_desktop.common import money_spin,result_label

class HipotecasWidget(QWidget):
    def __init__(self):
        super().__init__(); root=QHBoxLayout(self); grupo=QGroupBox("Datos base"); form=QFormLayout(grupo); self.precio=money_spin(value=50000); self.ingresos=money_spin(value=1710); self.gastos=money_spin(value=600); self.ahorro=money_spin(value=6500)
        for label,c in (("Precio compra",self.precio),("Ingresos mensuales",self.ingresos),("Gastos mensuales",self.gastos),("Ahorro disponible",self.ahorro)):form.addRow(label,c)
        b=QPushButton("Comparar 27 escenarios"); b.setObjectName("primary"); b.clicked.connect(self.calcular); form.addRow(b); panel=QWidget(); pl=QVBoxLayout(panel); self.resultado=result_label(); self.tabla=QTableWidget(0,6); self.tabla.setHorizontalHeaderLabels(("Plazo","Tipo","Financiación","Entrada","Cuota","Ratio")); pl.addWidget(self.resultado);pl.addWidget(self.tabla);root.addWidget(grupo,1);root.addWidget(panel,3);self.calcular()
    def calcular(self):
        r=comparar_escenarios(self.precio.value(),self.ingresos.value(),self.ahorro.value(),self.gastos.value()); rec=r["recomendado"]; self.resultado.setText(f"<b>Acción: {r['accion']}</b> · Recomendado: {rec['plazo']} años, {rec['interes']} %, financiación {rec['financiacion']} %, cuota {rec['cuota']:,.2f} €, ratio {rec['ratio']:.1f} %.")
        self.tabla.setRowCount(len(r["escenarios"]))
        for row,e in enumerate(r["escenarios"]):
            vals=(e["plazo"],f"{e['interes']} %",f"{e['financiacion']} %",f"{e['entrada']:,.0f} €",f"{e['cuota']:,.2f} €",f"{e['ratio']:.1f} %")
            for col,v in enumerate(vals):self.tabla.setItem(row,col,QTableWidgetItem(str(v)))
