"""Investment Score v2 interactivo."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFormLayout,QGroupBox,QHBoxLayout,QLabel,QSlider,QWidget
from app.core.investment_score import ETIQUETAS_V2,PESOS_V2,calcular_score_v2
from app.ui_desktop.common import result_label

class ScoreWidget(QWidget):
    def __init__(self):
        super().__init__(); root=QHBoxLayout(self); grupo=QGroupBox("Investment Score v2"); form=QFormLayout(grupo); self.sliders={}; self.labels={}
        for k,p in PESOS_V2.items():
            w=QWidget(); l=QHBoxLayout(w); l.setContentsMargins(0,0,0,0); s=QSlider(Qt.Orientation.Horizontal); s.setRange(0,100);s.setValue(50);v=QLabel("5.0");s.valueChanged.connect(lambda n,key=k:self.cambio(key,n));l.addWidget(s);l.addWidget(v);form.addRow(f"{ETIQUETAS_V2[k]} ({p:.0%})",w);self.sliders[k]=s;self.labels[k]=v
        self.resultado=result_label();root.addWidget(grupo,2);root.addWidget(self.resultado,1);self.calcular()
    def cambio(self,k,n):self.labels[k].setText(f"{n/10:.1f}");self.calcular()
    def calcular(self):
        r=calcular_score_v2({k:s.value()/10 for k,s in self.sliders.items()});self.resultado.setText(f"<h1>{r['score_total']:.1f}/100</h1><h2>{r['clasificacion']}</h2><p><b>Fortalezas:</b> {', '.join(r['puntos_fuertes']) or 'Por desarrollar'}</p><p><b>Debilidades:</b> {', '.join(r['puntos_debiles']) or 'Sin debilidades críticas'}</p><p><b>Acción recomendada:</b> {r['accion_recomendada']}</p><p>{r['recomendacion']}</p>")
