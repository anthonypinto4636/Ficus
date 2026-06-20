"""Indicadores de rentabilidad para inversiones inmobiliarias."""


def _no_negativo(**valores: float) -> None:
    if any(valor < 0 for valor in valores.values()):
        raise ValueError("Los valores económicos no pueden ser negativos.")


def rentabilidad_bruta(alquiler_anual: float, precio_compra: float) -> float:
    """Devuelve la rentabilidad bruta anual en porcentaje."""
    _no_negativo(alquiler_anual=alquiler_anual)
    if precio_compra <= 0:
        raise ValueError("El precio de compra debe ser positivo.")
    return alquiler_anual / precio_compra * 100


def calcular_rentabilidad_bruta(alquiler_mensual: float, precio_compra: float) -> float:
    """Alias de compatibilidad que recibe un alquiler mensual."""
    return rentabilidad_bruta(alquiler_mensual * 12, precio_compra)


def gastos_anuales(
    ibi: float,
    comunidad_mensual: float,
    seguro_anual: float,
    mantenimiento_anual: float,
    suministros_mensual: float,
) -> float:
    """Suma los principales gastos recurrentes de un inmueble."""
    _no_negativo(ibi=ibi, comunidad_mensual=comunidad_mensual, seguro_anual=seguro_anual,
                 mantenimiento_anual=mantenimiento_anual, suministros_mensual=suministros_mensual)
    return ibi + comunidad_mensual * 12 + seguro_anual + mantenimiento_anual + suministros_mensual * 12


def rentabilidad_neta(alquiler_anual: float, gastos: float, inversion: float) -> float:
    """Calcula la rentabilidad anual tras gastos sobre la inversión total."""
    _no_negativo(alquiler_anual=alquiler_anual, gastos=gastos)
    if inversion <= 0:
        raise ValueError("La inversión total debe ser positiva.")
    return (alquiler_anual - gastos) / inversion * 100


def cashflow_mensual(
    alquiler_mensual: float,
    cuota_hipoteca: float,
    comunidad_mensual: float,
    suministros_mensual: float,
    mantenimiento_mensual: float,
) -> float:
    """Calcula el flujo de caja mensual antes de impuestos."""
    _no_negativo(alquiler_mensual=alquiler_mensual, cuota_hipoteca=cuota_hipoteca,
                 comunidad_mensual=comunidad_mensual, suministros_mensual=suministros_mensual,
                 mantenimiento_mensual=mantenimiento_mensual)
    return alquiler_mensual - cuota_hipoteca - comunidad_mensual - suministros_mensual - mantenimiento_mensual


def inversion_total(precio_compra: float, impuestos: float, gastos_compra: float, reforma: float) -> float:
    """Suma adquisición, impuestos, gastos de compra y reforma inicial."""
    _no_negativo(precio_compra=precio_compra, impuestos=impuestos, gastos_compra=gastos_compra, reforma=reforma)
    return precio_compra + impuestos + gastos_compra + reforma


def clasificar_rentabilidad(rentabilidad_neta_porcentaje: float, cashflow: float) -> str:
    """Clasifica una inversión con los umbrales definidos para Fase 1."""
    if rentabilidad_neta_porcentaje < 4 or cashflow < 0:
        return "Débil"
    if rentabilidad_neta_porcentaje <= 7:
        return "Aceptable"
    return "Interesante"
