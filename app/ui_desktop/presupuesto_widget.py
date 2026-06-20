"""Presupuesto mensual persistente."""

from PySide6.QtWidgets import QFormLayout,QGroupBox,QHBoxLayout,QProgressBar,QPushButton,QVBoxLayout,QWidget
from app.core.presupuesto import calcular_presupuesto
from app.db.patrimonio_repository import guardar_presupuesto,obtener_perfil,obtener_presupuesto
from app.ui_desktop.common import money_spin,result_label

class PresupuestoWidget(QWidget):
    def __init__(self):
        super().__init__(); root=QHBoxLayout(self); grupo=QGroupBox("Presupuesto mensual"); form=QFormLayout(grupo)
        self.controles={k:money_spin() for k in ("ingresos_mensuales","gastos_fijos","gastos_variables","ahorro_objetivo","ahorro_real","objetivo_entrada")}
        for label,key in (("Ingresos", "ingresos_mensuales"),("Gastos fijos","gastos_fijos"),("Gastos variables","gastos_variables"),("Ahorro objetivo","ahorro_objetivo"),("Ahorro real","ahorro_real"),("Objetivo de entrada","objetivo_entrada")): form.addRow(label,self.controles[key])
        b=QPushButton("Guardar presupuesto"); b.setObjectName("primary"); b.clicked.connect(self.guardar); form.addRow(b)
        panel=QWidget(); pv=QVBoxLayout(panel); self.resultado=result_label(); self.barra=QProgressBar(); self.barra.setRange(0,100); pv.addWidget(self.resultado); pv.addWidget(self.barra); pv.addStretch(); root.addWidget(grupo,1); root.addWidget(panel,1); self.refresh()
    def calcular(self):
        d={k:c.value() for k,c in self.controles.items()}; p=obtener_perfil(); return calcular_presupuesto(**d,ahorro_disponible=p.ahorro_disponible)
    def guardar(self): guardar_presupuesto({k:c.value() for k,c in self.controles.items()}); self.mostrar()
    def mostrar(self):
        r=self.calcular(); self.barra.setValue(min(100,int(r["porcentaje_ahorro"]*2))); self.resultado.setText(f"<h2>Resumen</h2><p><b>Disponible teórico:</b> {r['disponible_teorico']:,.2f} €</p><p><b>Desviación:</b> {r['desviacion_mensual']:,.2f} €</p><p><b>Ratio de ahorro:</b> {r['porcentaje_ahorro']:.1f} %</p><p><b>Meses hasta entrada:</b> {r['meses_hasta_objetivo']}</p>")
    def refresh(self):
        p=obtener_presupuesto()
        for k,c in self.controles.items(): c.setValue(getattr(p,k))
        self.mostrar()
