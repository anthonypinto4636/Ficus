"""Operaciones CRUD y datos iniciales para inmuebles."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select

from app.db.database import SessionLocal
from app.db.models import Inmueble, Usuario


class InmuebleData(BaseModel):
    """Valida los datos editables de un inmueble."""

    model_config = ConfigDict(extra="ignore", from_attributes=True)
    nombre: str = Field(min_length=1, max_length=150)
    link: str | None = None
    localidad: str = ""
    provincia: str = "Burgos"
    tipo: str = "Vivienda"
    precio_anuncio: float = Field(default=0, ge=0)
    precio_objetivo: float = Field(default=0, ge=0)
    precio_maximo: float = Field(default=0, ge=0)
    metros: float = Field(default=0, ge=0)
    habitaciones: int = Field(default=0, ge=0)
    banos: int = Field(default=0, ge=0)
    estado: str = "Por revisar"
    calefaccion: str | None = None
    reforma_estimada: float = Field(default=0, ge=0)
    ibi_anual: float = Field(default=0, ge=0)
    comunidad_mensual: float = Field(default=0, ge=0)
    seguro_anual: float = Field(default=0, ge=0)
    alquiler_estimado_mensual: float = Field(default=0, ge=0)
    suministros_estimados_mensual: float = Field(default=0, ge=0)
    observaciones: str | None = None
    score_total: float = Field(default=0, ge=0, le=100)
    decision: str = "Pendiente"
    estado_tecnico: float = Field(default=5, ge=0, le=10)
    liquidez: float = Field(default=5, ge=0, le=10)
    calidad_vida: float = Field(default=5, ge=0, le=10)
    potencial_revalorizacion: float = Field(default=5, ge=0, le=10)
    riesgo_tecnico: float = Field(default=5, ge=0, le=10)
    riesgo_fiscal_legal: float = Field(default=5, ge=0, le=10)
    ayudas_aplicables: str | None = None
    precio_ideal: float = Field(default=0, ge=0)
    oferta_inicial: float = Field(default=0, ge=0)
    estrategia_negociacion: str | None = None
    decision_final: str = "Pedir más datos"
    notas_visita: str | None = None
    documentos_pendientes: str | None = None
    version_analisis: str = "v0.6"


def _usuario_base(sesion) -> Usuario:
    usuario = sesion.scalar(select(Usuario).limit(1))
    if usuario is None:
        usuario = Usuario(nombre="Usuario Ficus")
        sesion.add(usuario)
        sesion.flush()
    return usuario


def crear_inmueble(data: dict[str, Any] | InmuebleData) -> Inmueble:
    """Valida y persiste un inmueble nuevo."""
    validado = data if isinstance(data, InmuebleData) else InmuebleData.model_validate(data)
    with SessionLocal() as sesion:
        inmueble = Inmueble(**validado.model_dump(), usuario_id=_usuario_base(sesion).id)
        sesion.add(inmueble)
        sesion.commit()
        sesion.refresh(inmueble)
        sesion.expunge(inmueble)
        return inmueble


def listar_inmuebles() -> list[Inmueble]:
    """Devuelve todos los inmuebles, más recientes primero."""
    with SessionLocal() as sesion:
        resultado = list(sesion.scalars(select(Inmueble).order_by(Inmueble.id.desc())))
        for inmueble in resultado:
            sesion.expunge(inmueble)
        return resultado


def obtener_inmueble(inmueble_id: int) -> Inmueble | None:
    """Obtiene un inmueble por su identificador."""
    with SessionLocal() as sesion:
        inmueble = sesion.get(Inmueble, inmueble_id)
        if inmueble:
            sesion.expunge(inmueble)
        return inmueble


def actualizar_inmueble(inmueble_id: int, data: dict[str, Any] | InmuebleData) -> Inmueble | None:
    """Actualiza un inmueble existente con datos validados."""
    validado = data if isinstance(data, InmuebleData) else InmuebleData.model_validate(data)
    with SessionLocal() as sesion:
        inmueble = sesion.get(Inmueble, inmueble_id)
        if inmueble is None:
            return None
        for campo, valor in validado.model_dump().items():
            setattr(inmueble, campo, valor)
        sesion.commit()
        sesion.refresh(inmueble)
        sesion.expunge(inmueble)
        return inmueble


def eliminar_inmueble(inmueble_id: int) -> bool:
    """Elimina un inmueble y devuelve si existía."""
    with SessionLocal() as sesion:
        inmueble = sesion.get(Inmueble, inmueble_id)
        if inmueble is None:
            return False
        sesion.delete(inmueble)
        sesion.commit()
        return True


def cargar_datos_demo() -> int:
    """Carga tres inmuebles de ejemplo sin duplicar nombres."""
    demos = (
        {"nombre": "Casa Cameno", "localidad": "Cameno", "precio_anuncio": 50_000,
         "precio_objetivo": 47_000, "habitaciones": 3, "alquiler_estimado_mensual": 550,
         "score_total": 78, "decision": "Interesante"},
        {"nombre": "Piso Briviesca", "localidad": "Briviesca", "precio_anuncio": 45_000,
         "precio_objetivo": 42_000, "habitaciones": 2, "alquiler_estimado_mensual": 475,
         "score_total": 82, "decision": "Muy buena"},
        {"nombre": "Dúplex Briviesca", "localidad": "Briviesca", "tipo": "Dúplex",
         "precio_anuncio": 130_000, "precio_objetivo": 120_000, "habitaciones": 4,
         "alquiler_estimado_mensual": 850, "score_total": 69, "decision": "Vigilar"},
    )
    with SessionLocal() as sesion:
        existentes = set(sesion.scalars(select(Inmueble.nombre)).all())
    creados = 0
    for demo in demos:
        if demo["nombre"] not in existentes:
            crear_inmueble(demo)
            creados += 1
    return creados
