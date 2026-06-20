"""Ficha patrimonial completa de un inmueble."""

from PySide6.QtWidgets import QComboBox,QTextBrowser,QVBoxLayout,QWidget
from app.db.repository import listar_inmuebles

class FichaInmuebleWidget(QWidget):
    def __init__(self):
        super().__init__(); layout=QVBoxLayout(self); self.selector=QComboBox(); self.selector.currentIndexChanged.connect(self.mostrar); self.ficha=QTextBrowser(); layout.addWidget(self.selector); layout.addWidget(self.ficha,1); self.items=[]; self.refresh()
    def refresh(self):
        self.items=listar_inmuebles(); self.selector.blockSignals(True); self.selector.clear(); self.selector.addItems([f"#{i.id} · {i.nombre}" for i in self.items]); self.selector.blockSignals(False); self.mostrar()
    def mostrar(self):
        if not self.items: self.ficha.setHtml("<h2>Sin inmuebles</h2><p>Registra o importa un inmueble.</p>"); return
        i=self.items[max(0,self.selector.currentIndex())]; rent=i.alquiler_estimado_mensual*12/(i.precio_objetivo or i.precio_anuncio)*100 if (i.precio_objetivo or i.precio_anuncio) else 0
        self.ficha.setHtml(f"<h1>{i.nombre}</h1><h3>Resumen</h3><p>{i.tipo} en {i.localidad}, {i.provincia}. {i.habitaciones} habitaciones, {i.metros:g} m².</p><h3>Análisis financiero</h3><p>Precio anuncio: {i.precio_anuncio:,.0f} € · Ideal: {i.precio_ideal:,.0f} € · Objetivo: {i.precio_objetivo:,.0f} € · Máximo: {i.precio_maximo:,.0f} € · Rentabilidad estimada: {rent:.2f} %.</p><h3>Riesgo y calidad</h3><p>Estado técnico {i.estado_tecnico}/10 · Liquidez {i.liquidez}/10 · Calidad de vida {i.calidad_vida}/10 · Riesgo técnico {i.riesgo_tecnico}/10 · Riesgo fiscal/legal {i.riesgo_fiscal_legal}/10.</p><h3>Ayudas y estrategia</h3><p>{i.ayudas_aplicables or 'Pedir más datos'}<br>Oferta inicial: {i.oferta_inicial:,.0f} €<br>{i.estrategia_negociacion or 'Estrategia pendiente.'}</p><h3>Recomendación final</h3><p><b>{i.decision_final}</b> · Score {i.score_total:.1f}/100</p><h3>Checklist documental</h3><p>{i.documentos_pendientes or 'Nota simple, catastro, IBI, comunidad y certificado energético pendientes de verificar.'}</p>")
