"""Cálculos del simulador hipotecario de Proyecto Ficus."""


def _validar_no_negativos(**valores: float) -> None:
    if any(valor < 0 for valor in valores.values()):
        raise ValueError("Los importes y porcentajes no pueden ser negativos.")


def calcular_cuota(principal: float, interes_anual: float, plazo_anios: int) -> float:
    """Calcula la cuota mensual constante mediante el sistema francés."""
    _validar_no_negativos(principal=principal, interes_anual=interes_anual)
    if plazo_anios <= 0:
        raise ValueError("El plazo debe ser positivo.")
    meses = plazo_anios * 12
    interes_mensual = interes_anual / 100 / 12
    if interes_mensual == 0:
        return principal / meses
    return principal * interes_mensual / (1 - (1 + interes_mensual) ** -meses)


def calcular_cuota_mensual(capital: float, interes_anual: float, anos: int) -> float:
    """Alias compatible con la versión inicial del proyecto."""
    return calcular_cuota(capital, interes_anual, anos)


def calcular_intereses_totales(principal: float, interes_anual: float, plazo_anios: int) -> float:
    """Devuelve los intereses pagados durante toda la vida del préstamo."""
    return calcular_cuota(principal, interes_anual, plazo_anios) * plazo_anios * 12 - principal


def calcular_importe_financiado(precio: float, porcentaje_financiacion: float) -> float:
    """Calcula el capital prestado a partir del porcentaje de financiación."""
    _validar_no_negativos(precio=precio, porcentaje_financiacion=porcentaje_financiacion)
    if porcentaje_financiacion > 100:
        raise ValueError("La financiación no puede superar el 100 %.")
    return precio * porcentaje_financiacion / 100


def calcular_entrada(precio: float, porcentaje_financiacion: float) -> float:
    """Calcula la parte del precio que no cubre la hipoteca."""
    return precio - calcular_importe_financiado(precio, porcentaje_financiacion)


def calcular_ratio_endeudamiento(cuota: float, ingresos_mensuales: float) -> float:
    """Devuelve el porcentaje de ingresos destinado a la cuota."""
    _validar_no_negativos(cuota=cuota, ingresos_mensuales=ingresos_mensuales)
    if ingresos_mensuales == 0:
        raise ValueError("Los ingresos mensuales deben ser mayores que cero.")
    return cuota / ingresos_mensuales * 100


def calcular_meses_colchon(ahorro_disponible: float, gastos_mensuales: float, cuota_hipoteca: float) -> float:
    """Estima cuántos meses cubre el ahorro sin nuevos ingresos."""
    _validar_no_negativos(
        ahorro_disponible=ahorro_disponible,
        gastos_mensuales=gastos_mensuales,
        cuota_hipoteca=cuota_hipoteca,
    )
    salida_mensual = gastos_mensuales + cuota_hipoteca
    return ahorro_disponible / salida_mensual if salida_mensual else float("inf")


def recomendar_hipoteca(ratio: float, colchon_restante: float) -> str:
    """Clasifica la operación según endeudamiento y liquidez restante."""
    if ratio > 35 or colchon_restante < 0:
        return "No recomendable"
    if ratio >= 25:
        return "Vigilar"
    return "Viable"


def comparar_escenarios(precio: float, ingresos: float, ahorro: float, gastos_mensuales: float = 600) -> dict:
    """Compara 27 combinaciones y recomienda la alternativa más prudente viable."""
    escenarios = []
    for plazo in (20, 25, 30):
        for interes in (3.0, 3.5, 4.0):
            for financiacion in (80.0, 90.0, 97.5):
                principal = calcular_importe_financiado(precio, financiacion)
                entrada = calcular_entrada(precio, financiacion)
                cuota = calcular_cuota(principal, interes, plazo)
                ratio = calcular_ratio_endeudamiento(cuota, ingresos)
                colchon = ahorro - entrada
                viable = ratio <= 30 and colchon >= gastos_mensuales * 3
                escenarios.append({"plazo": plazo, "interes": interes, "financiacion": financiacion,
                    "principal": round(principal, 2), "entrada": round(entrada, 2),
                    "cuota": round(cuota, 2), "ratio": round(ratio, 2),
                    "colchon": round(colchon, 2), "viable": viable})
    viables = [e for e in escenarios if e["viable"]]
    if viables:
        recomendado = min(viables, key=lambda e: (e["financiacion"], e["plazo"], e["interes"]))
        accion = "Comprar" if recomendado["ratio"] < 25 else "Negociar"
    else:
        recomendado = min(escenarios, key=lambda e: (max(0, -e["colchon"]), e["ratio"], e["interes"]))
        accion = "Esperar"
    return {"escenarios": escenarios, "recomendado": recomendado, "accion": accion}
