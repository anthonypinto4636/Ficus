"""Dashboard principal con situación y próximos pasos."""

import streamlit as st

from app.db.repository import listar_inmuebles


def render() -> None:
    """Muestra el resumen de patrimonio y el perfil financiero base."""
    inmuebles = listar_inmuebles()
    mejor_score = max((item.score_total or 0 for item in inmuebles), default=0)
    st.title("Proyecto Ficus")
    st.caption("Gestión patrimonial y análisis inmobiliario")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Inmuebles guardados", len(inmuebles))
    c2.metric("Mejor Investment Score", f"{mejor_score:.1f}/100")
    c3.metric("Ahorro disponible", "6.000-7.000 €")
    c4.metric("Ahorro mensual", "650 €")
    st.subheader("Perfil financiero")
    st.write("33 años · 1.710 € netos/mes · Contrato indefinido · Sin deudas")
    st.write("Gastos fijos: 600 €/mes · Objetivo: libertad financiera y vida tranquila")
    st.info("Próxima acción recomendada: comparar viviendas económicas en Burgos y validar su financiación antes de visitar.")

