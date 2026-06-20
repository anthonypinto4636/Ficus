"""Ventana principal y navegación patrimonial v0.6."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame,QHBoxLayout,QLabel,QMainWindow,QPushButton,QStackedWidget,QVBoxLayout,QWidget
from app.ui_desktop.ajustes_widget import AjustesWidget,AyudasWidget
from app.ui_desktop.checklists_widget import ChecklistsWidget
from app.ui_desktop.dashboard_widget import DashboardWidget
from app.ui_desktop.ficha_inmueble_widget import FichaInmuebleWidget
from app.ui_desktop.hipotecas_widget import HipotecasWidget
from app.ui_desktop.importar_excel_widget import ImportarExcelWidget
from app.ui_desktop.inmuebles_widget import InmueblesWidget
from app.ui_desktop.perfil_widget import PerfilWidget
from app.ui_desktop.plan2045_widget import Plan2045Widget
from app.ui_desktop.presupuesto_widget import PresupuestoWidget
from app.ui_desktop.rentabilidad_widget import RentabilidadWidget
from app.ui_desktop.score_widget import ScoreWidget
from app.ui_desktop.styles import APP_STYLE

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__();self.setWindowTitle("Proyecto Ficus");self.resize(1320,850);self.setMinimumSize(1100,700);self.setStyleSheet(APP_STYLE);raiz=QWidget();rl=QHBoxLayout(raiz);rl.setContentsMargins(0,0,0,0);rl.setSpacing(0);rl.addWidget(self._sidebar());contenido=QWidget();cl=QVBoxLayout(contenido);cl.setContentsMargins(0,0,0,0);cl.setSpacing(0);barra=QFrame();barra.setObjectName("topbar");bl=QHBoxLayout(barra);self.titulo_modulo=QLabel("Dashboard");self.titulo_modulo.setObjectName("moduleTitle");bl.addWidget(self.titulo_modulo);cl.addWidget(barra);self.paginas=QStackedWidget();self.paginas.setContentsMargins(18,14,18,14)
        paginas=(DashboardWidget(),PerfilWidget(),PresupuestoWidget(),InmueblesWidget(),FichaInmuebleWidget(),HipotecasWidget(),RentabilidadWidget(),ScoreWidget(),AyudasWidget(),Plan2045Widget(),ChecklistsWidget(),ImportarExcelWidget(),AjustesWidget())
        for p in paginas:self.paginas.addWidget(p)
        cl.addWidget(self.paginas,1);rl.addWidget(contenido,1);self.setCentralWidget(raiz);self.botones[0].setChecked(True)
    def _sidebar(self):
        side=QFrame();side.setObjectName("sidebar");l=QVBoxLayout(side);l.setContentsMargins(0,0,0,12);marca=QLabel("Proyecto Ficus");marca.setObjectName("brand");l.addWidget(marca);self.botones=[];nombres=("Dashboard","Perfil Financiero","Presupuesto","Inmuebles","Ficha Inmueble","Hipotecas","Rentabilidad","Investment Score","Ayudas","Plan 2045","Checklists","Importar Excel Atlas","Ajustes")
        for i,n in enumerate(nombres):
            b=QPushButton(n);b.setObjectName("nav");b.setCheckable(True);b.setAutoExclusive(True);b.setCursor(Qt.CursorShape.PointingHandCursor);b.clicked.connect(lambda checked=False,x=i,name=n:self._cambiar_pagina(x,name));l.addWidget(b);self.botones.append(b)
        l.addStretch();v=QLabel("Versión patrimonial 0.6");v.setStyleSheet("color:#9fb6aa;padding:8px 18px;");l.addWidget(v);return side
    def _cambiar_pagina(self,i,n):
        self.paginas.setCurrentIndex(i);self.titulo_modulo.setText(n);p=self.paginas.currentWidget()
        if hasattr(p,"refresh"):p.refresh()
