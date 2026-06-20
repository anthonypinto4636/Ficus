"""Punto de entrada Streamlit de Proyecto Ficus."""

from pathlib import Path
import sys

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.db.database import init_db
from app.ui import comparador, dashboard, hipotecas, inmuebles, investment_score, rentabilidad


MODULES = (
    "Dashboard", "Perfil Financiero", "Inmuebles", "Hipotecas", "Rentabilidad",
    "Investment Score", "Comparador", "Ayudas", "Plan 2045",
)


def _pendiente(nombre: str) -> None:
    st.title(nombre)
    if nombre == "Perfil Financiero":
        st.write("33 años · 1.710 € netos/mes · 24.000 € brutos/año")
        st.write("Contrato indefinido · Ahorro: 6.000-7.000 € · Deudas: 0 €")
        st.write("Gastos fijos: 600 €/mes · Capacidad de ahorro: 650 €/mes")
        st.info("Objetivo: libertad financiera y vida tranquila mediante vivienda asequible en Burgos.")
    else:
        st.info("Módulo preparado para una próxima fase de desarrollo.")


def main() -> None:
    """Configura la base local y dirige al módulo seleccionado."""
    st.set_page_config(page_title="Proyecto Ficus", page_icon="🌿", layout="wide")
    init_db()
    st.sidebar.title("Proyecto Ficus")
    modulo = st.sidebar.radio("Módulos", MODULES)
    rutas = {
        "Dashboard": dashboard.render, "Inmuebles": inmuebles.render,
        "Hipotecas": hipotecas.render, "Rentabilidad": rentabilidad.render,
        "Investment Score": investment_score.render, "Comparador": comparador.render,
    }
    rutas.get(modulo, lambda: _pendiente(modulo))()


if __name__ == "__main__":
    main()
