"""Persistencia de perfil, presupuesto, plan, ayudas, checklists e importaciones."""

from typing import Any

from sqlalchemy import delete, select

from app.db.database import SessionLocal
from app.db.models import (
    Ayuda, ChecklistItem, ImportacionLog, PerfilPatrimonial, PlanAnual, PresupuestoMensual,
)


DEFAULT_PROFILE = {
    "edad": 33, "ingreso_neto_mensual": 1710, "bruto_anual": 24000,
    "tipo_contrato": "Indefinido", "antiguedad_anos": 1, "ahorro_disponible": 6500,
    "gastos_fijos": 600, "capacidad_ahorro_mensual": 650, "deudas": 0,
    "patrimonio_neto": 6500, "objetivo_principal": "Libertad financiera y vida tranquila",
    "estabilidad_laboral": "Alta", "riesgo_financiero": "Bajo",
}


def _detach(sesion, objeto):
    sesion.expunge(objeto)
    return objeto


def obtener_perfil() -> PerfilPatrimonial:
    """Obtiene el perfil único y lo crea con valores base si no existe."""
    with SessionLocal() as sesion:
        perfil = sesion.get(PerfilPatrimonial, 1)
        if perfil is None:
            perfil = PerfilPatrimonial(id=1, **DEFAULT_PROFILE)
            sesion.add(perfil)
            sesion.commit()
            sesion.refresh(perfil)
        return _detach(sesion, perfil)


def guardar_perfil(datos: dict[str, Any]) -> PerfilPatrimonial:
    """Actualiza el perfil financiero persistente."""
    with SessionLocal() as sesion:
        perfil = sesion.get(PerfilPatrimonial, 1) or PerfilPatrimonial(id=1)
        for clave, valor in datos.items():
            if hasattr(perfil, clave):
                setattr(perfil, clave, valor)
        sesion.add(perfil)
        sesion.commit(); sesion.refresh(perfil)
        return _detach(sesion, perfil)


def obtener_presupuesto() -> PresupuestoMensual:
    """Obtiene o crea el presupuesto mensual único."""
    with SessionLocal() as sesion:
        item = sesion.get(PresupuestoMensual, 1)
        if item is None:
            item = PresupuestoMensual(id=1)
            sesion.add(item); sesion.commit(); sesion.refresh(item)
        return _detach(sesion, item)


def guardar_presupuesto(datos: dict[str, float]) -> PresupuestoMensual:
    """Actualiza el presupuesto mensual."""
    with SessionLocal() as sesion:
        item = sesion.get(PresupuestoMensual, 1) or PresupuestoMensual(id=1)
        for clave, valor in datos.items():
            if hasattr(item, clave): setattr(item, clave, valor)
        sesion.add(item); sesion.commit(); sesion.refresh(item)
        return _detach(sesion, item)


AYUDAS_BASE = (
    ("Mi Primera Vivienda Castilla y León", "Junta de Castilla y León", "Menor de 36 años, primera vivienda y límites de ingresos", "Financiación de hasta el 97,5 %"),
    ("ITP reducido 0,01%", "Junta de Castilla y León", "Vivienda habitual joven en municipio rural y límites fiscales", "Tipo reducido sujeto a verificación"),
    ("Deducción joven vivienda rural", "Agencia Tributaria / Junta", "Edad, residencia y municipio elegible", "Deducción fiscal autonómica"),
    ("Rehabilitación energética", "Administración competente", "Actuación y mejora energética acreditada", "Subvención o deducción según convocatoria"),
    ("Ayudas municipales/rurales pendientes de comprobar", "Ayuntamiento / Diputación", "Depende de municipio y convocatoria", "Beneficio por confirmar"),
)


def inicializar_ayudas() -> None:
    """Carga el catálogo inicial sin duplicar nombres."""
    with SessionLocal() as sesion:
        existentes = set(sesion.scalars(select(Ayuda.nombre)).all())
        for nombre, admin, requisitos, beneficio in AYUDAS_BASE:
            if nombre not in existentes:
                sesion.add(Ayuda(nombre=nombre, administracion=admin, requisitos=requisitos,
                                  beneficio=beneficio, estado="Pendiente", compatible=False))
        sesion.commit()


def listar_ayudas() -> list[Ayuda]:
    inicializar_ayudas()
    with SessionLocal() as sesion:
        items=list(sesion.scalars(select(Ayuda).order_by(Ayuda.nombre)))
        return [_detach(sesion, item) for item in items]


def importar_ayudas(datos: list[dict[str, Any]]) -> int:
    """Añade ayudas importadas sin sobrescribir entradas por nombre."""
    with SessionLocal() as sesion:
        existentes=set(sesion.scalars(select(Ayuda.nombre)).all()); creadas=0
        for dato in datos:
            if dato.get("nombre") and dato["nombre"] not in existentes:
                sesion.add(Ayuda(**dato)); existentes.add(dato["nombre"]); creadas+=1
        sesion.commit(); return creadas


CHECKLISTS = {
    "Compra": ("Nota simple", "Catastro", "IBI", "Comunidad", "Derramas", "Certificado energético", "Electricidad", "Fontanería", "Calefacción", "Tejado", "Humedades", "Arras", "Tasación", "Notaría", "Registro"),
    "Hipoteca": ("DNI", "Vida laboral", "Contrato", "Nóminas/certificado ingresos", "Extractos", "Certificado no titularidad", "Precontrato", "Tasación", "FEIN", "FIAE", "Acta notarial", "Firma"),
}


def inicializar_checklists() -> None:
    with SessionLocal() as sesion:
        existentes={(c,n) for c,n in sesion.execute(select(ChecklistItem.categoria, ChecklistItem.nombre))}
        for categoria, nombres in CHECKLISTS.items():
            for nombre in nombres:
                if (categoria, nombre) not in existentes:
                    sesion.add(ChecklistItem(categoria=categoria, nombre=nombre))
        sesion.commit()


def listar_checklist() -> list[ChecklistItem]:
    inicializar_checklists()
    with SessionLocal() as sesion:
        items=list(sesion.scalars(select(ChecklistItem).order_by(ChecklistItem.categoria, ChecklistItem.id)))
        return [_detach(sesion, item) for item in items]


def actualizar_checklist(item_id: int, completado: bool) -> None:
    with SessionLocal() as sesion:
        item=sesion.get(ChecklistItem, item_id)
        if item: item.completado=completado; sesion.commit()


def reemplazar_plan(filas: list[dict[str, Any]]) -> None:
    with SessionLocal() as sesion:
        sesion.execute(delete(PlanAnual))
        sesion.add_all([PlanAnual(**fila) for fila in filas]); sesion.commit()


def listar_plan() -> list[PlanAnual]:
    with SessionLocal() as sesion:
        items=list(sesion.scalars(select(PlanAnual).order_by(PlanAnual.ano)))
        return [_detach(sesion, item) for item in items]


def registrar_importacion(archivo: str, hojas: int, registros: int, errores: list[str], estado: str) -> None:
    with SessionLocal() as sesion:
        sesion.add(ImportacionLog(archivo=archivo, hojas=hojas, registros_importados=registros,
                                  errores="\n".join(errores) or None, estado=estado)); sesion.commit()
