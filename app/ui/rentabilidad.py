"""Simulador de rentabilidad y flujo de caja."""

import streamlit as st

from app.core.rentabilidad import (
    cashflow_mensual, clasificar_rentabilidad, gastos_anuales, inversion_total,
    rentabilidad_bruta, rentabilidad_neta,
)


def render() -> None:
    """Calcula el retorno de una operación de alquiler."""
    st.title("Rentabilidad")
    c1, c2, c3 = st.columns(3)
    alquiler = c1.number_input("Alquiler mensual (€)", min_value=0.0, value=600.0)
    precio = c2.number_input("Precio compra (€)", min_value=0.01, value=50_000.0)
    cuota = c3.number_input("Hipoteca mensual (€)", min_value=0.0, value=220.0)
    comunidad = c1.number_input("Comunidad mensual (€)", min_value=0.0, value=40.0)
    ibi = c2.number_input("IBI anual (€)", min_value=0.0, value=300.0)
    seguro = c3.number_input("Seguro anual (€)", min_value=0.0, value=240.0)
    mantenimiento = c1.number_input("Mantenimiento anual (€)", min_value=0.0, value=600.0)
    suministros = c2.number_input("Suministros mensuales (€)", min_value=0.0, value=0.0)
    reforma = c3.number_input("Reforma (€)", min_value=0.0, value=5_000.0)
    impuestos = c1.number_input("Impuestos compra (€)", min_value=0.0, value=4_000.0)
    otros_gastos = c2.number_input("Otros gastos compra (€)", min_value=0.0, value=1_000.0)
    ingreso_anual = alquiler * 12
    gastos = gastos_anuales(ibi, comunidad, seguro, mantenimiento, suministros)
    inversion = inversion_total(precio, impuestos, otros_gastos, reforma)
    bruta = rentabilidad_bruta(ingreso_anual, precio)
    neta = rentabilidad_neta(ingreso_anual, gastos, inversion)
    flujo = cashflow_mensual(alquiler, cuota, comunidad, suministros, mantenimiento / 12)
    decision = clasificar_rentabilidad(neta, flujo)
    columnas = st.columns(5)
    for columna, titulo, valor in zip(columnas,
        ("Ingreso anual", "Gastos anuales", "Rentabilidad bruta", "Rentabilidad neta", "Cashflow mensual"),
        (f"{ingreso_anual:,.2f} €", f"{gastos:,.2f} €", f"{bruta:.2f} %", f"{neta:.2f} %", f"{flujo:,.2f} €")):
        columna.metric(titulo, valor)
    (st.success if decision == "Interesante" else st.warning if decision == "Aceptable" else st.error)(decision)
