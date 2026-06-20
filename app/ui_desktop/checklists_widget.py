"""Checklists persistentes de compra e hipoteca."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QTableWidget,QTableWidgetItem,QVBoxLayout,QWidget
from app.db.patrimonio_repository import actualizar_checklist,listar_checklist

class ChecklistsWidget(QWidget):
    def __init__(self):
        super().__init__(); l=QVBoxLayout(self); self.tabla=QTableWidget(0,3); self.tabla.setHorizontalHeaderLabels(("Checklist","Elemento","Completado")); self.tabla.itemChanged.connect(self.cambio); l.addWidget(self.tabla); self.refresh()
    def refresh(self):
        self.tabla.blockSignals(True); items=listar_checklist(); self.tabla.setRowCount(len(items))
        for r,i in enumerate(items):
            cat=QTableWidgetItem(i.categoria); cat.setData(Qt.ItemDataRole.UserRole,i.id); self.tabla.setItem(r,0,cat); self.tabla.setItem(r,1,QTableWidgetItem(i.nombre)); check=QTableWidgetItem(); check.setFlags(check.flags()|Qt.ItemFlag.ItemIsUserCheckable); check.setCheckState(Qt.CheckState.Checked if i.completado else Qt.CheckState.Unchecked); self.tabla.setItem(r,2,check)
        self.tabla.blockSignals(False)
    def cambio(self,item):
        if item.column()==2: actualizar_checklist(int(self.tabla.item(item.row(),0).data(Qt.ItemDataRole.UserRole)),item.checkState()==Qt.CheckState.Checked)
