"""Configuración de la conexión local con SQLite."""

from pathlib import Path
import shutil
import sys

from sqlalchemy import create_engine, inspect, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker


def _data_dir() -> Path:
    """Devuelve una carpeta persistente tanto en código fuente como en el EXE."""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent / "data"
    return Path(__file__).resolve().parents[1] / "data"


DATA_DIR = _data_dir()
DATA_DIR.mkdir(parents=True, exist_ok=True)
DATABASE_PATH = DATA_DIR / "ficus.sqlite"
LEGACY_DATABASE_PATH = Path(__file__).resolve().parents[1] / "data" / "ficus.db"
if not DATABASE_PATH.exists() and LEGACY_DATABASE_PATH.exists() and LEGACY_DATABASE_PATH != DATABASE_PATH:
    shutil.copy2(LEGACY_DATABASE_PATH, DATABASE_PATH)
DATABASE_URL = f"sqlite:///{DATABASE_PATH.as_posix()}"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


class Base(DeclarativeBase):
    """Clase base declarativa para los modelos SQLAlchemy."""


def init_db() -> None:
    """Crea las tablas que todavía no existen en la base de datos local."""
    from app.db import models  # noqa: F401

    Base.metadata.create_all(bind=engine)
    _migrar_inmuebles()
    _migrar_ayudas()


def _migrar_inmuebles() -> None:
    """Añade columnas nuevas a una base de Fase 0 sin destruir sus datos."""
    inspector = inspect(engine)
    if "inmuebles" not in inspector.get_table_names():
        return
    existentes = {columna["name"] for columna in inspector.get_columns("inmuebles")}
    columnas = {
        "direccion": "VARCHAR(255)", "precio_compra": "FLOAT DEFAULT 0",
        "alquiler_mensual": "FLOAT DEFAULT 0",
        "link": "VARCHAR(500)", "localidad": "VARCHAR(120) DEFAULT ''",
        "provincia": "VARCHAR(120) DEFAULT 'Burgos'", "tipo": "VARCHAR(60) DEFAULT 'Vivienda'",
        "precio_anuncio": "FLOAT DEFAULT 0", "precio_objetivo": "FLOAT DEFAULT 0",
        "precio_maximo": "FLOAT DEFAULT 0", "metros": "FLOAT DEFAULT 0",
        "habitaciones": "INTEGER DEFAULT 0", "banos": "INTEGER DEFAULT 0",
        "estado": "VARCHAR(80) DEFAULT 'Por revisar'", "calefaccion": "VARCHAR(100)",
        "reforma_estimada": "FLOAT DEFAULT 0", "ibi_anual": "FLOAT DEFAULT 0",
        "comunidad_mensual": "FLOAT DEFAULT 0", "seguro_anual": "FLOAT DEFAULT 0",
        "alquiler_estimado_mensual": "FLOAT DEFAULT 0",
        "suministros_estimados_mensual": "FLOAT DEFAULT 0", "observaciones": "TEXT",
        "score_total": "FLOAT DEFAULT 0", "decision": "VARCHAR(80) DEFAULT 'Pendiente'",
        "fecha_creacion": "DATETIME",
        "estado_tecnico": "FLOAT DEFAULT 5", "liquidez": "FLOAT DEFAULT 5",
        "calidad_vida": "FLOAT DEFAULT 5", "potencial_revalorizacion": "FLOAT DEFAULT 5",
        "riesgo_tecnico": "FLOAT DEFAULT 5", "riesgo_fiscal_legal": "FLOAT DEFAULT 5",
        "ayudas_aplicables": "TEXT", "precio_ideal": "FLOAT DEFAULT 0",
        "oferta_inicial": "FLOAT DEFAULT 0", "estrategia_negociacion": "TEXT",
        "decision_final": "VARCHAR(80) DEFAULT 'Pedir más datos'", "notas_visita": "TEXT",
        "documentos_pendientes": "TEXT", "fecha_analisis": "DATE",
        "version_analisis": "VARCHAR(30) DEFAULT 'v0.6'",
    }
    with engine.begin() as conexion:
        for nombre, definicion in columnas.items():
            if nombre not in existentes:
                conexion.execute(text(f"ALTER TABLE inmuebles ADD COLUMN {nombre} {definicion}"))


def _migrar_ayudas() -> None:
    """Amplía la tabla histórica de ayudas con los campos v0.6."""
    inspector = inspect(engine)
    if "ayudas" not in inspector.get_table_names():
        return
    existentes = {columna["name"] for columna in inspector.get_columns("ayudas")}
    columnas = {
        "administracion": "VARCHAR(160) DEFAULT 'Por verificar'", "requisitos": "TEXT",
        "beneficio": "TEXT", "documentacion_necesaria": "TEXT",
        "estado": "VARCHAR(50) DEFAULT 'Pendiente'", "compatible": "BOOLEAN DEFAULT 0",
        "observaciones": "TEXT", "link_oficial": "VARCHAR(500)",
    }
    with engine.begin() as conexion:
        for nombre, definicion in columnas.items():
            if nombre not in existentes:
                conexion.execute(text(f"ALTER TABLE ayudas ADD COLUMN {nombre} {definicion}"))
