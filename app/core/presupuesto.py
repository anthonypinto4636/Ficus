"""Motor de presupuesto mensual y objetivo de entrada."""


def calcular_presupuesto(ingresos_mensuales: float, gastos_fijos: float, gastos_variables: float,
                         ahorro_objetivo: float, ahorro_real: float, ahorro_disponible: float = 0,
                         objetivo_entrada: float = 12000) -> dict[str, float]:
    """Calcula desviación, ratio de ahorro y meses hasta la entrada."""
    valores=(ingresos_mensuales, gastos_fijos, gastos_variables, ahorro_objetivo,
             ahorro_real, ahorro_disponible, objetivo_entrada)
    if any(valor < 0 for valor in valores):
        raise ValueError("Los valores del presupuesto no pueden ser negativos.")
    disponible_teorico = ingresos_mensuales - gastos_fijos - gastos_variables
    desviacion = ahorro_real - ahorro_objetivo
    porcentaje = ahorro_real / ingresos_mensuales * 100 if ingresos_mensuales else 0
    pendiente = max(0, objetivo_entrada - ahorro_disponible)
    meses = pendiente / ahorro_real if ahorro_real else float("inf")
    return {"disponible_teorico": round(disponible_teorico, 2), "desviacion_mensual": round(desviacion, 2),
            "porcentaje_ahorro": round(porcentaje, 2), "meses_hasta_objetivo": round(meses, 1)}
