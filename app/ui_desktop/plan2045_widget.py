"""Tabla anual del Plan 2045."""

from PySide6.QtWidgets import QHeaderView,QPushButton,QTableWidget,QTableWidgetItem,QVBoxLayout,QWidget
from app.core.plan2045 import generar_plan_2045
from app.db.patrimonio_repository import listar_plan,obtener_perfil,reemplazar_plan

class Plan2045Widget(QWidget):
    def __init__(self):
        super().__init__(); l=QVBoxLayout(self); b=QPushButton("Regenerar plan base 2026-2045"); b.setObjectName("primary"); b.clicked.connect(self.regenerar); self.tabla=QTableWidget(); l.addWidget(b); l.addWidget(self.tabla); self.refresh()
    def regenerar(self):
        p=obtener_perfil(); reemplazar_plan(generar_plan_2045(p.edad,p.patrimonio_neto,p.capacidad_ahorro_mensual)); self.refresh()
    def refresh(self):
        items=listar_plan()
        if not items: self.regenerar(); return
        headers=("Año","Edad","Patrimonio","Ahorro anual","Inmuebles","Deuda","Pasivos/mes","Objetivo laboral","Objetivo vital","Acción clave"); self.tabla.setColumnCount(len(headers)); self.tabla.setHorizontalHeaderLabels(headers); self.tabla.setRowCount(len(items))
        for r,i in enumerate(items):
            vals=(i.ano,i.edad,f"{i.patrimonio_objetivo:,.0f} €",f"{i.ahorro_anual:,.0f} €",i.inmuebles_objetivo,f"{i.deuda_pendiente_estimada:,.0f} €",f"{i.ingresos_pasivos_objetivo:,.0f} €",i.objetivo_laboral,i.objetivo_vital,i.accion_clave)
            for c,v in enumerate(vals): self.tabla.setItem(r,c,QTableWidgetItem(str(v)))
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
