"""Estilos visuales compartidos por la aplicación de escritorio."""


APP_STYLE = """
QMainWindow, QWidget { background: #f4f6f3; color: #26352d; font-family: 'Segoe UI'; font-size: 14px; }
#sidebar { background: #183f30; min-width: 240px; max-width: 240px; }
QFrame#sidebar QLabel { background: #183f30; }
#brand { color: white; font-size: 22px; font-weight: 700; padding: 24px 18px; }
QPushButton#nav { color: #dfece5; background: transparent; border: 0; text-align: left;
    padding: 8px 18px; font-size: 13px; }
QPushButton#nav:hover { background: #285b47; }
QPushButton#nav:checked { background: #347357; color: white; font-weight: 600; border-left: 4px solid #d5ad55; }
#topbar { background: white; border-bottom: 1px solid #dce3df; }
#moduleTitle { font-size: 22px; font-weight: 700; color: #183f30; padding: 12px 22px; }
QGroupBox { background: white; border: 1px solid #dce3df; border-radius: 8px; margin-top: 12px;
    padding: 16px 12px 12px 12px; font-weight: 600; }
QGroupBox::title { subcontrol-origin: margin; left: 12px; padding: 0 5px; }
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QTextEdit { background: white; border: 1px solid #bdc9c2;
    border-radius: 5px; padding: 7px; min-height: 22px; }
QPushButton#primary { background: #2f6b4f; color: white; border: 0; border-radius: 5px; padding: 9px 18px; font-weight: 600; }
QPushButton#primary:hover { background: #24543e; }
QPushButton#danger { background: #a64444; color: white; border: 0; border-radius: 5px; padding: 8px 15px; }
QTableWidget { background: white; border: 1px solid #dce3df; gridline-color: #e8ece9; }
QHeaderView::section { background: #e7eee9; padding: 7px; border: 0; font-weight: 600; }
#card { background: white; border: 1px solid #dce3df; border-radius: 10px; }
#cardTitle { color: #607269; font-size: 13px; }
#cardValue { color: #183f30; font-size: 22px; font-weight: 700; }
#result { background: #e8f2ec; border: 1px solid #b9d2c3; border-radius: 8px; padding: 12px; }
#muted { color: #63736b; }
"""
