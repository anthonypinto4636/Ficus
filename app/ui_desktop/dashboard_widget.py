"""Dashboard patrimonial conectado a SQLite."""

from PySide6.QtWidgets import QGridLayout,QLabel,QVBoxLayout,QWidget
from app.core.financiero import PerfilFinanciero,analizar_perfil
from app.db.patrimonio_repository import obtener_perfil
from app.db.repository import listar_inmuebles
from app.ui_desktop.common import MetricCard

class DashboardWidget(QWidget):
    def __init__(self):
        super().__init__(); self.layout=QVBoxLayout(self); self.titulo=QLabel("Resumen patrimonial"); self.titulo.setStyleSheet("font-size:20px;font-weight:600"); self.layout.addWidget(self.titulo); self.grid=QGridLayout(); self.layout.addLayout(self.grid); self.alertas=QLabel(); self.alertas.setObjectName("result"); self.alertas.setWordWrap(True); self.layout.addWidget(self.alertas); self.layout.addStretch(); self.refresh()
    def refresh(self):
        while self.grid.count():
            w=self.grid.takeAt(0).widget()
            if w:w.deleteLater()
        p=obtener_perfil(); a=analizar_perfil(PerfilFinanciero(**{k:getattr(p,k) for k in PerfilFinanciero.model_fields})); inmuebles=listar_inmuebles(); mejor=max(inmuebles,key=lambda i:i.score_total or 0,default=None)
        ratio=p.capacidad_ahorro_mensual/p.ingreso_neto_mensual*100 if p.ingreso_neto_mensual else 0
        datos=(("Patrimonio neto",f"{p.patrimonio_neto:,.0f} €"),("Ahorro disponible",f"{p.ahorro_disponible:,.0f} €"),("Ahorro mensual",f"{p.capacidad_ahorro_mensual:,.0f} €"),("Gastos fijos",f"{p.gastos_fijos:,.0f} €"),("Ratio de ahorro",f"{ratio:.1f} %"),("Capacidad hipotecaria",f"{a['capacidad_hipotecaria_estimada']:,.0f} €"),("Inmuebles analizados",str(len(inmuebles))),("Mejor oportunidad",f"{mejor.nombre} · {mejor.score_total:.0f}/100" if mejor else "Sin datos"))
        for n,(t,v) in enumerate(datos):self.grid.addWidget(MetricCard(t,v),n//4,n%4)
        alertas=a["alertas"] or ["Sin alertas críticas"]
        self.alertas.setText(f"<b>Próxima acción:</b> {a['proxima_accion']}<br><b>Alertas patrimoniales:</b> {' · '.join(alertas)}")
