"""Construye el ejecutable Windows de Proyecto Ficus con PyInstaller."""

from pathlib import Path
import shutil

import PyInstaller.__main__


ROOT = Path(__file__).resolve().parent
ENTRY_POINT = ROOT / "app" / "main_desktop.py"
ICON = ROOT / "assets" / "icon.ico"


def build() -> Path:
    """Genera dist/ProyectoFicus.exe como aplicación sin consola."""
    separator = ";"  # Separador de --add-data en Windows.
    argumentos = [
        str(ENTRY_POINT),
        "--onefile",
        "--windowed",
        "--name=ProyectoFicus",
        "--noconfirm",
        "--clean",
        f"--paths={ROOT}",
        f"--distpath={ROOT / 'dist'}",
        f"--workpath={ROOT / 'build'}",
        f"--specpath={ROOT / 'build'}",
        f"--add-data={ICON}{separator}assets",
        f"--icon={ICON}",
    ]
    PyInstaller.__main__.run(argumentos)
    ejecutable = ROOT / "dist" / "ProyectoFicus.exe"
    if not ejecutable.exists():
        raise FileNotFoundError("PyInstaller terminó sin crear ProyectoFicus.exe")
    data_dir = ejecutable.parent / "data"
    data_dir.mkdir(exist_ok=True)
    legacy_database = ROOT / "app" / "data" / "ficus.sqlite"
    if legacy_database.exists() and not (data_dir / "ficus.sqlite").exists():
        shutil.copy2(legacy_database, data_dir / "ficus.sqlite")
    return ejecutable


if __name__ == "__main__":
    ruta = build()
    print(f"Ejecutable creado: {ruta}")
