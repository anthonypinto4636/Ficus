"""Selección, previsualización y confirmación de Excel Atlas."""

from PySide6.QtWidgets import QFileDialog,QHBoxLayout,QLabel,QMessageBox,QPushButton,QTableWidget,QTableWidgetItem,QVBoxLayout,QWidget
from app.core.excel_importer import inspeccionar_excel
from app.db.patrimonio_repository import guardar_perfil,importar_ayudas,registrar_importacion
from app.db.repository import crear_inmueble,listar_inmuebles

class ImportarExcelWidget(QWidget):
    def __init__(self):
        super().__init__(); l=QVBoxLayout(self); acciones=QHBoxLayout(); abrir=QPushButton("Seleccionar Plan_de_Vida_Atlas_v2.xlsx"); abrir.setObjectName("primary"); abrir.clicked.connect(self.seleccionar); self.confirmar=QPushButton("Confirmar importación"); self.confirmar.setEnabled(False); self.confirmar.clicked.connect(self.importar); acciones.addWidget(abrir); acciones.addWidget(self.confirmar); self.resumen=QLabel("La inspección no modifica SQLite."); self.tabla=QTableWidget(0,4); self.tabla.setHorizontalHeaderLabels(("Tipo","Nombre","Localidad / valor","Estado")); l.addLayout(acciones); l.addWidget(self.resumen); l.addWidget(self.tabla); self.resultado=None
    def seleccionar(self):
        ruta,_=QFileDialog.getOpenFileName(self,"Abrir Excel Atlas","","Excel (*.xlsx)")
        if not ruta:return
        try:self.resultado=inspeccionar_excel(ruta)
        except ValueError as e: QMessageBox.critical(self,"Excel no válido",str(e)); return
        filas=[("Perfil",k,str(v),"Previsualizado") for k,v in self.resultado.perfil.items()]+[("Inmueble",i["nombre"],i["localidad"],"Previsualizado") for i in self.resultado.inmuebles]+[("Ayuda",a["nombre"],"",a["estado"]) for a in self.resultado.ayudas]
        self.tabla.setRowCount(len(filas))
        for r,fila in enumerate(filas):
            for c,v in enumerate(fila): self.tabla.setItem(r,c,QTableWidgetItem(str(v)))
        self.resumen.setText(f"{len(self.resultado.hojas)} hojas · {len(self.resultado.perfil)} datos de perfil · {len(self.resultado.inmuebles)} inmuebles · {len(self.resultado.ayudas)} ayudas · Errores: {len(self.resultado.errores)}"); self.confirmar.setEnabled(True)
    def importar(self):
        if not self.resultado:return
        if QMessageBox.question(self,"Confirmar","Se añadirán datos reconocidos. El perfil existente se actualizará. ¿Continuar?")!=QMessageBox.StandardButton.Yes:return
        guardar_perfil(self.resultado.perfil); existentes={i.nombre for i in listar_inmuebles()}; creados=0
        for item in self.resultado.inmuebles:
            if item["nombre"] not in existentes: crear_inmueble(item); creados+=1
        ayudas=importar_ayudas(self.resultado.ayudas); registrar_importacion(self.resultado.archivo,len(self.resultado.hojas),creados+ayudas,self.resultado.errores,"Importado"); QMessageBox.information(self,"Importación completada",f"Se añadieron {creados} inmuebles y {ayudas} ayudas. No se duplicaron nombres existentes.")
