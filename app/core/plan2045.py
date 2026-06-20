"""Generación del plan patrimonial anual 2026-2045."""


def generar_plan_2045(edad_inicial: int = 33, patrimonio_inicial: float = 6500,
                      ahorro_mensual: float = 650) -> list[dict]:
    """Crea una senda razonable y editable de veinte años."""
    filas=[]
    patrimonio=patrimonio_inicial
    deuda=0.0
    for indice, ano in enumerate(range(2026, 2046)):
        ahorro_anual=ahorro_mensual*12*(1.02**indice)
        patrimonio += ahorro_anual
        inmuebles=0 if ano == 2026 else min(4, 1+(ano-2027)//6)
        if inmuebles and deuda == 0: deuda=45000
        deuda=max(0, deuda-1800 if inmuebles else 0)
        pasivos=inmuebles*350
        filas.append({"ano": ano, "edad": edad_inicial+indice, "patrimonio_objetivo": round(patrimonio,2),
            "ahorro_anual": round(ahorro_anual,2), "inmuebles_objetivo": inmuebles,
            "deuda_pendiente_estimada": round(deuda,2), "ingresos_pasivos_objetivo": pasivos,
            "objetivo_laboral": "Consolidar teletrabajo" if ano < 2032 else "Trabajo opcional y flexible",
            "objetivo_vital": "Base tranquila" if ano < 2030 else "Libertad geográfica gradual",
            "accion_clave": "Preparar primera compra" if ano == 2026 else "Revisar patrimonio y riesgos"})
    return filas
