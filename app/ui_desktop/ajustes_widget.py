"""Catálogo de ayudas y ajustes locales."""

from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QHeaderView,QLabel,QPushButton,QTableWidget,QTableWidgetItem,QVBoxLayout,QWidget
from app.db.database import DATABASE_PATH
from app.db.patrimonio_repository import listar_ayudas

class AyudasWidget(QWidget):
    def __init__(self):
        super().__init__();l=QVBoxLayout(self);self.tabla=QTableWidget(0,6);self.tabla.setHorizontalHeaderLabels(("Nombre","Administración","Requisitos","Beneficio","Estado","Compatible"));l.addWidget(self.tabla);self.refresh()
    def refresh(self):
        items=listar_ayudas();self.tabla.setRowCount(len(items))
        for r,i in enumerate(items):
            for c,v in enumerate((i.nombre,i.administracion,i.requisitos or "",i.beneficio or "",i.estado,"Sí" if i.compatible else "No")):self.tabla.setItem(r,c,QTableWidgetItem(str(v)))
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
class AjustesWidget(QWidget):
    def __init__(self):
        super().__init__();l=QVBoxLayout(self);info=QLabel(f"<h2>Proyecto Ficus v0.6</h2><p>Datos locales: {DATABASE_PATH}</p><p>PySide6 principal · Streamlit compatible.</p>");info.setObjectName("result");info.setWordWrap(True);l.addWidget(info);b=QPushButton("Abrir carpeta de datos");b.setObjectName("primary");b.clicked.connect(lambda:QDesktopServices.openUrl(QUrl.fromLocalFile(str(DATABASE_PATH.parent))));l.addWidget(b);l.addStretch()
