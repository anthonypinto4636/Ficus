"""Simulador hipotecario interactivo."""

import streamlit as st

from app.core.hipotecas import (
    calcular_cuota, calcular_entrada, calcular_importe_financiado,
    calcular_intereses_totales, calcular_meses_colchon, calcular_ratio_endeudamiento,
    recomendar_hipoteca,
)


def render() -> None:
    """Muestra el escenario hipotecario y su diagnóstico."""
    st.title("Simulador hipotecario")
    st.caption("Escenario inicial: compra de 50.000 € con financiación del 97,5 %.")
    c1, c2, c3 = st.columns(3)
    precio = c1.number_input("Precio de compra (€)", min_value=0.01, value=50_000.0, step=1_000.0)
    financiacion = c2.number_input("Financiación (%)", 0.0, 100.0, 97.5, 0.5)
    interes = c3.number_input("Interés anual (%)", 0.0, 20.0, 3.5, 0.1)
    plazo = c1.number_input("Plazo (años)", 1, 50, 30)
    ingresos = c2.number_input("Ingresos mensuales (€)", min_value=0.01, value=1_710.0)
    gastos = c3.number_input("Gastos mensuales (€)", min_value=0.0, value=600.0)
    ahorro = c1.number_input("Ahorro disponible (€)", min_value=0.0, value=6_000.0)
    gastos_iniciales = c2.number_input("Gastos iniciales estimados (€)", min_value=0.0, value=0.0)
    reforma = c3.number_input("Reforma inicial (€)", min_value=0.0, value=0.0)

    principal = calcular_importe_financiado(precio, financiacion)
    entrada = calcular_entrada(precio, financiacion)
    cuota = calcular_cuota(principal, interes, plazo)
    intereses = calcular_intereses_totales(principal, interes, plazo)
    ratio = calcular_ratio_endeudamiento(cuota, ingresos)
    colchon = ahorro - entrada - gastos_iniciales - reforma
    meses = calcular_meses_colchon(max(colchon, 0), gastos, cuota)
    recomendacion = recomendar_hipoteca(ratio, colchon)
    cols = st.columns(4)
    cols[0].metric("Importe financiado", f"{principal:,.2f} €")
    cols[1].metric("Entrada necesaria", f"{entrada:,.2f} €")
    cols[2].metric("Cuota mensual", f"{cuota:,.2f} €")
    cols[3].metric("Intereses totales", f"{intereses:,.2f} €")
    cols = st.columns(3)
    cols[0].metric("Ratio endeudamiento", f"{ratio:.1f} %")
    cols[1].metric("Colchón restante", f"{colchon:,.2f} €")
    cols[2].metric("Meses sin ingresos", f"{meses:.1f}")
    (st.success if recomendacion == "Viable" else st.warning if recomendacion == "Vigilar" else st.error)(recomendacion)
