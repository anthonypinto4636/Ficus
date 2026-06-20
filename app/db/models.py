"""Modelos iniciales de persistencia de Proyecto Ficus."""

from datetime import date, datetime
from typing import Optional

from sqlalchemy import Date, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class Usuario(Base):
    """Persona cuyo patrimonio se gestiona en la aplicación."""

    __tablename__ = "usuarios"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(120))
    email: Mapped[Optional[str]] = mapped_column(String(255), unique=True)
    creado_en: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    inmuebles: Mapped[list["Inmueble"]] = relationship(back_populates="usuario")
    objetivos: Mapped[list["Objetivo"]] = relationship(back_populates="usuario")


class Pais(Base):
    """País asociado a inmuebles, ayudas y reglas futuras."""

    __tablename__ = "paises"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), unique=True)
    codigo_iso: Mapped[str] = mapped_column(String(3), unique=True)


class Inmueble(Base):
    """Activo inmobiliario real o candidato a inversión."""

    __tablename__ = "inmuebles"
    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))
    pais_id: Mapped[Optional[int]] = mapped_column(ForeignKey("paises.id"))
    nombre: Mapped[str] = mapped_column(String(150))
    # Se conservan para poder abrir bases creadas durante la Fase 0.
    direccion: Mapped[Optional[str]] = mapped_column(String(255))
    precio_compra: Mapped[float] = mapped_column(Float, default=0)
    alquiler_mensual: Mapped[float] = mapped_column(Float, default=0)
    link: Mapped[Optional[str]] = mapped_column(String(500))
    localidad: Mapped[str] = mapped_column(String(120), default="")
    provincia: Mapped[str] = mapped_column(String(120), default="Burgos")
    tipo: Mapped[str] = mapped_column(String(60), default="Vivienda")
    precio_anuncio: Mapped[float] = mapped_column(Float, default=0)
    precio_objetivo: Mapped[float] = mapped_column(Float, default=0)
    precio_maximo: Mapped[float] = mapped_column(Float, default=0)
    metros: Mapped[float] = mapped_column(Float, default=0)
    habitaciones: Mapped[int] = mapped_column(Integer, default=0)
    banos: Mapped[int] = mapped_column(Integer, default=0)
    estado: Mapped[str] = mapped_column(String(80), default="Por revisar")
    calefaccion: Mapped[Optional[str]] = mapped_column(String(100))
    reforma_estimada: Mapped[float] = mapped_column(Float, default=0)
    ibi_anual: Mapped[float] = mapped_column(Float, default=0)
    comunidad_mensual: Mapped[float] = mapped_column(Float, default=0)
    seguro_anual: Mapped[float] = mapped_column(Float, default=0)
    alquiler_estimado_mensual: Mapped[float] = mapped_column(Float, default=0)
    suministros_estimados_mensual: Mapped[float] = mapped_column(Float, default=0)
    observaciones: Mapped[Optional[str]] = mapped_column(Text)
    score_total: Mapped[float] = mapped_column(Float, default=0)
    decision: Mapped[str] = mapped_column(String(80), default="Pendiente")
    fecha_creacion: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    estado_tecnico: Mapped[float] = mapped_column(Float, default=5)
    liquidez: Mapped[float] = mapped_column(Float, default=5)
    calidad_vida: Mapped[float] = mapped_column(Float, default=5)
    potencial_revalorizacion: Mapped[float] = mapped_column(Float, default=5)
    riesgo_tecnico: Mapped[float] = mapped_column(Float, default=5)
    riesgo_fiscal_legal: Mapped[float] = mapped_column(Float, default=5)
    ayudas_aplicables: Mapped[Optional[str]] = mapped_column(Text)
    precio_ideal: Mapped[float] = mapped_column(Float, default=0)
    oferta_inicial: Mapped[float] = mapped_column(Float, default=0)
    estrategia_negociacion: Mapped[Optional[str]] = mapped_column(Text)
    decision_final: Mapped[str] = mapped_column(String(80), default="Pedir más datos")
    notas_visita: Mapped[Optional[str]] = mapped_column(Text)
    documentos_pendientes: Mapped[Optional[str]] = mapped_column(Text)
    fecha_analisis: Mapped[date] = mapped_column(Date, default=date.today)
    version_analisis: Mapped[str] = mapped_column(String(30), default="v0.6")
    usuario: Mapped["Usuario"] = relationship(back_populates="inmuebles")
    hipoteca: Mapped[Optional["Hipoteca"]] = relationship(back_populates="inmueble")


class Hipoteca(Base):
    """Financiación hipotecaria asociada a un inmueble."""

    __tablename__ = "hipotecas"
    id: Mapped[int] = mapped_column(primary_key=True)
    inmueble_id: Mapped[int] = mapped_column(ForeignKey("inmuebles.id"), unique=True)
    capital_inicial: Mapped[float] = mapped_column(Float)
    interes_anual: Mapped[float] = mapped_column(Float)
    plazo_anos: Mapped[int]
    inmueble: Mapped["Inmueble"] = relationship(back_populates="hipoteca")


class Ayuda(Base):
    """Ayuda pública o privada relevante para el usuario."""

    __tablename__ = "ayudas"
    id: Mapped[int] = mapped_column(primary_key=True)
    pais_id: Mapped[Optional[int]] = mapped_column(ForeignKey("paises.id"))
    nombre: Mapped[str] = mapped_column(String(180))
    descripcion: Mapped[Optional[str]] = mapped_column(Text)
    importe_estimado: Mapped[Optional[float]] = mapped_column(Float)
    fecha_limite: Mapped[Optional[date]] = mapped_column(Date)
    administracion: Mapped[str] = mapped_column(String(160), default="Por verificar")
    requisitos: Mapped[Optional[str]] = mapped_column(Text)
    beneficio: Mapped[Optional[str]] = mapped_column(Text)
    documentacion_necesaria: Mapped[Optional[str]] = mapped_column(Text)
    estado: Mapped[str] = mapped_column(String(50), default="Pendiente")
    compatible: Mapped[bool] = mapped_column(default=False)
    observaciones: Mapped[Optional[str]] = mapped_column(Text)
    link_oficial: Mapped[Optional[str]] = mapped_column(String(500))


class Decision(Base):
    """Registro de una decisión patrimonial y su justificación."""

    __tablename__ = "decisiones"
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(180))
    descripcion: Mapped[Optional[str]] = mapped_column(Text)
    estado: Mapped[str] = mapped_column(String(30), default="pendiente")
    creada_en: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Objetivo(Base):
    """Meta financiera con importe y fecha objetivo opcionales."""

    __tablename__ = "objetivos"
    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))
    nombre: Mapped[str] = mapped_column(String(180))
    importe_objetivo: Mapped[Optional[float]] = mapped_column(Float)
    fecha_objetivo: Mapped[Optional[date]] = mapped_column(Date)
    usuario: Mapped["Usuario"] = relationship(back_populates="objetivos")


class PerfilPatrimonial(Base):
    """Perfil financiero persistente utilizado por los motores patrimoniales."""

    __tablename__ = "perfil_patrimonial"
    id: Mapped[int] = mapped_column(primary_key=True, default=1)
    edad: Mapped[int] = mapped_column(Integer, default=33)
    ingreso_neto_mensual: Mapped[float] = mapped_column(Float, default=1710)
    bruto_anual: Mapped[float] = mapped_column(Float, default=24000)
    tipo_contrato: Mapped[str] = mapped_column(String(80), default="Indefinido")
    antiguedad_anos: Mapped[float] = mapped_column(Float, default=1)
    ahorro_disponible: Mapped[float] = mapped_column(Float, default=6500)
    gastos_fijos: Mapped[float] = mapped_column(Float, default=600)
    capacidad_ahorro_mensual: Mapped[float] = mapped_column(Float, default=650)
    deudas: Mapped[float] = mapped_column(Float, default=0)
    patrimonio_neto: Mapped[float] = mapped_column(Float, default=6500)
    objetivo_principal: Mapped[str] = mapped_column(Text, default="Libertad financiera y vida tranquila")
    estabilidad_laboral: Mapped[str] = mapped_column(String(50), default="Alta")
    riesgo_financiero: Mapped[str] = mapped_column(String(50), default="Bajo")
    capacidad_hipotecaria_estimada: Mapped[float] = mapped_column(Float, default=0)
    colchon_seguridad_meses: Mapped[float] = mapped_column(Float, default=0)


class PresupuestoMensual(Base):
    """Presupuesto mensual consolidado del usuario."""

    __tablename__ = "presupuesto_mensual"
    id: Mapped[int] = mapped_column(primary_key=True, default=1)
    ingresos_mensuales: Mapped[float] = mapped_column(Float, default=1710)
    gastos_fijos: Mapped[float] = mapped_column(Float, default=600)
    gastos_variables: Mapped[float] = mapped_column(Float, default=310)
    ahorro_objetivo: Mapped[float] = mapped_column(Float, default=650)
    ahorro_real: Mapped[float] = mapped_column(Float, default=650)
    objetivo_entrada: Mapped[float] = mapped_column(Float, default=12000)


class PlanAnual(Base):
    """Hito anual del Plan 2045."""

    __tablename__ = "plan_anual"
    id: Mapped[int] = mapped_column(primary_key=True)
    ano: Mapped[int] = mapped_column(Integer, unique=True)
    edad: Mapped[int] = mapped_column(Integer)
    patrimonio_objetivo: Mapped[float] = mapped_column(Float)
    ahorro_anual: Mapped[float] = mapped_column(Float)
    inmuebles_objetivo: Mapped[int] = mapped_column(Integer)
    deuda_pendiente_estimada: Mapped[float] = mapped_column(Float)
    ingresos_pasivos_objetivo: Mapped[float] = mapped_column(Float)
    objetivo_laboral: Mapped[str] = mapped_column(String(200))
    objetivo_vital: Mapped[str] = mapped_column(String(200))
    accion_clave: Mapped[str] = mapped_column(String(250))


class ChecklistItem(Base):
    """Elemento persistente de una lista de verificación."""

    __tablename__ = "checklist_items"
    id: Mapped[int] = mapped_column(primary_key=True)
    categoria: Mapped[str] = mapped_column(String(50))
    nombre: Mapped[str] = mapped_column(String(160))
    completado: Mapped[bool] = mapped_column(default=False)
    notas: Mapped[Optional[str]] = mapped_column(Text)


class ImportacionLog(Base):
    """Registro auditable de una inspección o importación de Excel Atlas."""

    __tablename__ = "importaciones_log"
    id: Mapped[int] = mapped_column(primary_key=True)
    archivo: Mapped[str] = mapped_column(String(500))
    hojas: Mapped[int] = mapped_column(Integer, default=0)
    registros_importados: Mapped[int] = mapped_column(Integer, default=0)
    errores: Mapped[Optional[str]] = mapped_column(Text)
    estado: Mapped[str] = mapped_column(String(40), default="Inspeccionado")
    creado_en: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
