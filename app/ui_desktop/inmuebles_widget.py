"""Gestión de inmuebles en la interfaz de escritorio."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox, QFormLayout, QGroupBox, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QMessageBox, QPushButton, QSpinBox, QTableWidget,
    QTableWidgetItem, QTextEdit, QVBoxLayout, QWidget, QTabWidget, QDoubleSpinBox,
)
from pydantic import ValidationError

from app.db.repository import crear_inmueble, eliminar_inmueble, listar_inmuebles
from app.ui_desktop.common import money_spin


class InmueblesWidget(QWidget):
    """Permite registrar, listar y eliminar inmuebles en SQLite."""

    def __init__(self) -> None:
        super().__init__()
        layout = QHBoxLayout(self)
        layout.setSpacing(18)
        layout.addWidget(self._crear_formulario(), 1)
        layout.addWidget(self._crear_tabla(), 2)
        self.refresh()

    def _crear_formulario(self) -> QGroupBox:
        grupo = QGroupBox("Nuevo inmueble")
        contenedor = QVBoxLayout(grupo)
        tabs = QTabWidget(); basico=QWidget(); layout=QFormLayout(basico)
        self.nombre = QLineEdit()
        self.nombre.setPlaceholderText("Ej. Piso Briviesca")
        self.link = QLineEdit()
        self.localidad = QLineEdit()
        self.provincia = QLineEdit("Burgos")
        self.tipo = QComboBox()
        self.tipo.addItems(("Casa", "Piso", "Dúplex", "Vivienda", "Otro"))
        self.precio = money_spin(value=50_000)
        self.metros = money_spin(maximum=100_000)
        self.metros.setSuffix(" m²")
        self.metros.setDecimals(1)
        self.habitaciones = QSpinBox()
        self.habitaciones.setRange(0, 100)
        self.banos = QSpinBox()
        self.banos.setRange(0, 100)
        self.observaciones = QTextEdit()
        self.observaciones.setMaximumHeight(85)
        campos = (
            ("Nombre *", self.nombre), ("Link", self.link), ("Localidad", self.localidad),
            ("Provincia", self.provincia), ("Tipo", self.tipo), ("Precio", self.precio),
            ("Metros", self.metros), ("Habitaciones", self.habitaciones),
            ("Baños", self.banos), ("Observaciones", self.observaciones),
        )
        for etiqueta, control in campos:
            layout.addRow(etiqueta, control)
        tabs.addTab(basico,"Datos principales")
        analisis=QWidget(); avanzado=QFormLayout(analisis)
        def score():
            c=QDoubleSpinBox();c.setRange(0,10);c.setValue(5);c.setSingleStep(.5);return c
        self.estado_tecnico=score();self.liquidez=score();self.calidad_vida=score();self.revalorizacion=score();self.riesgo_tecnico=score();self.riesgo_fiscal=score();self.precio_ideal=money_spin();self.precio_maximo=money_spin();self.oferta_inicial=money_spin();self.ayudas=QLineEdit();self.estrategia=QTextEdit();self.estrategia.setMaximumHeight(55);self.decision_final=QComboBox();self.decision_final.addItems(("Pedir más datos","Comprar","Negociar","Vigilar","Descartar","Esperar"));self.notas_visita=QLineEdit();self.documentos=QLineEdit()
        for label,c in (("Estado técnico 0-10",self.estado_tecnico),("Liquidez 0-10",self.liquidez),("Calidad de vida 0-10",self.calidad_vida),("Potencial revalorización",self.revalorizacion),("Riesgo técnico",self.riesgo_tecnico),("Riesgo fiscal/legal",self.riesgo_fiscal),("Precio ideal",self.precio_ideal),("Precio máximo",self.precio_maximo),("Oferta inicial",self.oferta_inicial),("Ayudas aplicables",self.ayudas),("Estrategia negociación",self.estrategia),("Decisión final",self.decision_final),("Notas de visita",self.notas_visita),("Documentos pendientes",self.documentos)):avanzado.addRow(label,c)
        tabs.addTab(analisis,"Análisis Atlas");contenedor.addWidget(tabs)
        guardar = QPushButton("Guardar inmueble")
        guardar.setObjectName("primary")
        guardar.clicked.connect(self.guardar)
        contenedor.addWidget(guardar)
        return grupo

    def _crear_tabla(self) -> QGroupBox:
        grupo = QGroupBox("Inmuebles guardados")
        layout = QVBoxLayout(grupo)
        self.resumen = QLabel()
        self.resumen.setObjectName("muted")
        layout.addWidget(self.resumen)
        self.tabla = QTableWidget(0, 7)
        self.tabla.setHorizontalHeaderLabels(("ID", "Nombre", "Localidad", "Tipo", "Precio", "m²", "Hab."))
        self.tabla.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.tabla.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.tabla.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.tabla.verticalHeader().setVisible(False)
        cabecera = self.tabla.horizontalHeader()
        cabecera.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        cabecera.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        layout.addWidget(self.tabla)
        acciones = QHBoxLayout()
        recargar = QPushButton("Actualizar tabla")
        recargar.clicked.connect(self.refresh)
        eliminar = QPushButton("Eliminar seleccionado")
        eliminar.setObjectName("danger")
        eliminar.clicked.connect(self.eliminar)
        acciones.addWidget(recargar)
        acciones.addStretch()
        acciones.addWidget(eliminar)
        layout.addLayout(acciones)
        return grupo

    def guardar(self) -> None:
        """Valida el formulario y persiste el inmueble."""
        try:
            crear_inmueble({
                "nombre": self.nombre.text().strip(), "link": self.link.text().strip() or None,
                "localidad": self.localidad.text().strip(), "provincia": self.provincia.text().strip(),
                "tipo": self.tipo.currentText(), "precio_anuncio": self.precio.value(),
                "precio_objetivo": self.precio.value(), "metros": self.metros.value(),
                "habitaciones": self.habitaciones.value(), "banos": self.banos.value(),
                "observaciones": self.observaciones.toPlainText().strip() or None,
                "estado_tecnico":self.estado_tecnico.value(),"liquidez":self.liquidez.value(),
                "calidad_vida":self.calidad_vida.value(),"potencial_revalorizacion":self.revalorizacion.value(),
                "riesgo_tecnico":self.riesgo_tecnico.value(),"riesgo_fiscal_legal":self.riesgo_fiscal.value(),
                "precio_ideal":self.precio_ideal.value(),"precio_maximo":self.precio_maximo.value(),
                "oferta_inicial":self.oferta_inicial.value(),"ayudas_aplicables":self.ayudas.text() or None,
                "estrategia_negociacion":self.estrategia.toPlainText() or None,
                "decision_final":self.decision_final.currentText(),"notas_visita":self.notas_visita.text() or None,
                "documentos_pendientes":self.documentos.text() or None,
            })
        except ValidationError:
            QMessageBox.warning(self, "Datos incompletos", "Escribe al menos un nombre para el inmueble.")
            return
        except Exception as error:
            QMessageBox.critical(self, "Error al guardar", str(error))
            return
        self.nombre.clear()
        self.link.clear()
        self.localidad.clear()
        self.observaciones.clear()
        self.refresh()
        QMessageBox.information(self, "Inmueble guardado", "El inmueble se ha guardado correctamente.")

    def refresh(self) -> None:
        """Recarga la tabla desde SQLite."""
        inmuebles = listar_inmuebles()
        self.tabla.setRowCount(len(inmuebles))
        for fila, inmueble in enumerate(inmuebles):
            valores = (
                inmueble.id, inmueble.nombre, inmueble.localidad, inmueble.tipo,
                f"{inmueble.precio_anuncio:,.2f} €", f"{inmueble.metros:g}", inmueble.habitaciones,
            )
            for columna, valor in enumerate(valores):
                item = QTableWidgetItem(str(valor))
                if columna in (0, 4, 5, 6):
                    item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.tabla.setItem(fila, columna, item)
        self.resumen.setText(f"{len(inmuebles)} inmueble(s) registrado(s)")

    def eliminar(self) -> None:
        """Elimina la fila seleccionada después de confirmar."""
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Sin selección", "Selecciona un inmueble en la tabla.")
            return
        inmueble_id = int(self.tabla.item(fila, 0).text())
        nombre = self.tabla.item(fila, 1).text()
        respuesta = QMessageBox.question(self, "Eliminar inmueble", f"¿Eliminar '{nombre}'?")
        if respuesta == QMessageBox.StandardButton.Yes:
            eliminar_inmueble(inmueble_id)
            self.refresh()
