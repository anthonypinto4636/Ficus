"""Edición persistente del perfil financiero avanzado."""

from PySide6.QtWidgets import QComboBox, QFormLayout, QGroupBox, QHBoxLayout, QLineEdit, QMessageBox, QPushButton, QSpinBox, QWidget

from app.core.financiero import PerfilFinanciero, analizar_perfil
from app.db.patrimonio_repository import guardar_perfil, obtener_perfil
from app.ui_desktop.common import money_spin, result_label


class PerfilWidget(QWidget):
    def __init__(self):
        super().__init__(); layout=QHBoxLayout(self); grupo=QGroupBox("Datos personales y bancarios"); form=QFormLayout(grupo)
        self.edad=QSpinBox(); self.edad.setRange(18,100)
        self.ingreso=money_spin(); self.bruto=money_spin(); self.contrato=QComboBox(); self.contrato.addItems(("Indefinido","Temporal","Autónomo","Otro"))
        self.antiguedad=money_spin(60); self.antiguedad.setSuffix(" años"); self.ahorro=money_spin(); self.gastos=money_spin(); self.capacidad=money_spin(); self.deudas=money_spin(); self.patrimonio=money_spin()
        self.objetivo=QLineEdit(); self.estabilidad=QComboBox(); self.estabilidad.addItems(("Alta","Media","Baja")); self.riesgo=QComboBox(); self.riesgo.addItems(("Bajo","Medio","Alto"))
        for label,control in (("Edad",self.edad),("Ingreso neto mensual",self.ingreso),("Bruto anual",self.bruto),("Contrato",self.contrato),("Antigüedad",self.antiguedad),("Ahorro disponible",self.ahorro),("Gastos fijos",self.gastos),("Ahorro mensual",self.capacidad),("Deudas",self.deudas),("Patrimonio neto",self.patrimonio),("Objetivo principal",self.objetivo),("Estabilidad laboral",self.estabilidad),("Riesgo financiero",self.riesgo)): form.addRow(label,control)
        boton=QPushButton("Guardar perfil"); boton.setObjectName("primary"); boton.clicked.connect(self.guardar); form.addRow(boton)
        self.resultado=result_label(); layout.addWidget(grupo,2); layout.addWidget(self.resultado,1); self.refresh()

    def _datos(self):
        return {"edad":self.edad.value(),"ingreso_neto_mensual":self.ingreso.value(),"bruto_anual":self.bruto.value(),"tipo_contrato":self.contrato.currentText(),"antiguedad_anos":self.antiguedad.value(),"ahorro_disponible":self.ahorro.value(),"gastos_fijos":self.gastos.value(),"capacidad_ahorro_mensual":self.capacidad.value(),"deudas":self.deudas.value(),"patrimonio_neto":self.patrimonio.value(),"objetivo_principal":self.objetivo.text(),"estabilidad_laboral":self.estabilidad.currentText(),"riesgo_financiero":self.riesgo.currentText()}

    def guardar(self):
        perfil=PerfilFinanciero(**self._datos()); analisis=analizar_perfil(perfil); datos=self._datos()|{"capacidad_hipotecaria_estimada":analisis["capacidad_hipotecaria_estimada"],"colchon_seguridad_meses":analisis["colchon_seguridad_meses"]}; guardar_perfil(datos); self._mostrar(analisis); QMessageBox.information(self,"Perfil guardado","El perfil financiero se ha actualizado.")

    def _mostrar(self,a): self.resultado.setText(f"<h2>Diagnóstico</h2><p><b>Capacidad hipotecaria:</b> {a['capacidad_hipotecaria_estimada']:,.0f} €</p><p><b>Colchón:</b> {a['colchon_seguridad_meses']:.1f} meses</p><p><b>Ratio ahorro:</b> {a['ratio_ahorro']:.1f} %</p><p><b>Alertas:</b> {', '.join(a['alertas']) or 'Sin alertas críticas'}</p>")

    def refresh(self):
        p=obtener_perfil(); self.edad.setValue(p.edad); self.ingreso.setValue(p.ingreso_neto_mensual); self.bruto.setValue(p.bruto_anual); self.contrato.setCurrentText(p.tipo_contrato); self.antiguedad.setValue(p.antiguedad_anos); self.ahorro.setValue(p.ahorro_disponible); self.gastos.setValue(p.gastos_fijos); self.capacidad.setValue(p.capacidad_ahorro_mensual); self.deudas.setValue(p.deudas); self.patrimonio.setValue(p.patrimonio_neto); self.objetivo.setText(p.objetivo_principal); self.estabilidad.setCurrentText(p.estabilidad_laboral); self.riesgo.setCurrentText(p.riesgo_financiero); self._mostrar(analizar_perfil(PerfilFinanciero(**self._datos())))
