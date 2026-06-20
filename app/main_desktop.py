"""Punto de entrada de la aplicación de escritorio Proyecto Ficus."""

from pathlib import Path
import sys

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.db.database import init_db
from app.ui_desktop.main_window import MainWindow


def asset_path(nombre: str) -> Path:
    """Resuelve recursos incluidos por PyInstaller o disponibles en desarrollo."""
    base = Path(getattr(sys, "_MEIPASS", PROJECT_ROOT))
    return base / "assets" / nombre


def main() -> int:
    """Inicializa SQLite y abre la ventana principal."""
    init_db()
    app = QApplication(sys.argv)
    app.setApplicationName("Proyecto Ficus")
    app.setOrganizationName("Proyecto Ficus")
    icono = asset_path("icon.ico")
    if icono.exists():
        app.setWindowIcon(QIcon(str(icono)))
    ventana = MainWindow()
    ventana.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
