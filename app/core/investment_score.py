"""Investment Score explicable de Proyecto Ficus."""

from collections.abc import Mapping


PESOS = {
    "precio_negociacion": 0.15,
    "estado_tecnico": 0.15,
    "rentabilidad": 0.20,
    "liquidez": 0.15,
    "riesgo_legal_fiscal": 0.10,
    "ayudas_disponibles": 0.10,
    "calidad_vida": 0.10,
    "potencial_futuro": 0.05,
}

ETIQUETAS = {
    "precio_negociacion": "Precio y negociación",
    "estado_tecnico": "Estado técnico",
    "rentabilidad": "Rentabilidad",
    "liquidez": "Liquidez",
    "riesgo_legal_fiscal": "Riesgo legal/fiscal",
    "ayudas_disponibles": "Ayudas disponibles",
    "calidad_vida": "Calidad de vida",
    "potencial_futuro": "Potencial futuro",
}

PESOS_V2 = {
    "precio_negociacion": 0.13, "estado_tecnico": 0.12, "rentabilidad": 0.18,
    "liquidez": 0.12, "riesgo_legal_fiscal": 0.10, "ayudas_disponibles": 0.08,
    "calidad_vida": 0.10, "potencial_futuro": 0.07, "encaje_estrategico": 0.10,
}
ETIQUETAS_V2 = {**ETIQUETAS, "encaje_estrategico": "Encaje estratégico"}


def calcular_score(datos_score: Mapping[str, float]) -> dict[str, float | str]:
    """Calcula una nota ponderada sobre 100 y su recomendación."""
    faltantes = set(PESOS) - set(datos_score)
    if faltantes:
        raise ValueError(f"Faltan bloques del score: {', '.join(sorted(faltantes))}")
    if any(not 0 <= float(datos_score[clave]) <= 10 for clave in PESOS):
        raise ValueError("Todas las puntuaciones deben estar entre 0 y 10.")

    total = round(sum(float(datos_score[clave]) * peso for clave, peso in PESOS.items()) * 10, 2)
    if total >= 90:
        clasificacion = "Oportunidad excelente"
        recomendacion = "Priorizar análisis técnico y negociación final."
    elif total >= 80:
        clasificacion = "Muy buena"
        recomendacion = "Avanzar con comprobaciones legales y financieras."
    elif total >= 70:
        clasificacion = "Interesante"
        recomendacion = "Profundizar en riesgos y buscar un mejor precio."
    elif total >= 60:
        clasificacion = "Vigilar"
        recomendacion = "Mantener en seguimiento, sin comprometer capital todavía."
    else:
        clasificacion = "Descartar"
        recomendacion = "Buscar alternativas con mejor equilibrio de riesgo y retorno."
    return {"score_total": total, "clasificacion": clasificacion, "recomendacion": recomendacion}


def calcular_score_v2(datos_score: Mapping[str, float]) -> dict:
    """Calcula el score v2, fortalezas, debilidades y acción normalizada."""
    faltantes=set(PESOS_V2)-set(datos_score)
    if faltantes: raise ValueError(f"Faltan bloques: {', '.join(sorted(faltantes))}")
    if any(not 0 <= float(datos_score[k]) <= 10 for k in PESOS_V2):
        raise ValueError("Todas las puntuaciones deben estar entre 0 y 10.")
    total=round(sum(float(datos_score[k])*p for k,p in PESOS_V2.items())*10, 2)
    if total >= 85: clasificacion, accion = "Oportunidad excelente", "Comprar"
    elif total >= 75: clasificacion, accion = "Muy buena", "Negociar"
    elif total >= 65: clasificacion, accion = "Interesante", "Vigilar"
    elif total >= 50: clasificacion, accion = "Débil", "Esperar"
    else: clasificacion, accion = "No recomendable", "Descartar"
    fuertes=[ETIQUETAS_V2[k] for k in PESOS_V2 if float(datos_score[k]) >= 7]
    debiles=[ETIQUETAS_V2[k] for k in PESOS_V2 if float(datos_score[k]) < 5]
    if len(datos_score) < len(PESOS_V2): accion="Pedir más datos"
    return {"score_total": total, "clasificacion": clasificacion, "puntos_fuertes": fuertes,
            "puntos_debiles": debiles, "accion_recomendada": accion,
            "recomendacion": f"{accion}: revisar evidencia de los bloques débiles antes de decidir."}
