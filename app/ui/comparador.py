"""Comparador de dos o tres inmuebles guardados."""

import streamlit as st

from app.db.repository import listar_inmuebles


def _rentabilidad(inmueble) -> float:
    precio = inmueble.precio_objetivo or inmueble.precio_anuncio
    return inmueble.alquiler_estimado_mensual * 12 / precio * 100 if precio else 0


def render() -> None:
    """Ordena por score y muestra una comparación lado a lado."""
    st.title("Comparador de inmuebles")
    inmuebles = sorted(listar_inmuebles(), key=lambda item: item.score_total or 0, reverse=True)
    if not inmuebles:
        st.info("Guarda o carga inmuebles demo para poder compararlos.")
        return
    mejor = inmuebles[0]
    st.success(f"Mejor inmueble por score: {mejor.nombre} ({mejor.score_total:.1f}/100)")
    st.dataframe([{"Nombre": i.nombre, "Precio": i.precio_objetivo or i.precio_anuncio,
                   "Localidad": i.localidad, "Habitaciones": i.habitaciones,
                   "Rentabilidad estimada": f"{_rentabilidad(i):.2f} %",
                   "Score": i.score_total, "Decisión": i.decision} for i in inmuebles],
                 hide_index=True, width="stretch")
    opciones = {f"#{i.id} · {i.nombre}": i for i in inmuebles}
    elegidos = st.multiselect("Selecciona 2 o 3 inmuebles", opciones, max_selections=3)
    if len(elegidos) == 1:
        st.warning("Selecciona al menos dos inmuebles.")
    elif len(elegidos) >= 2:
        columnas = st.columns(len(elegidos))
        for columna, etiqueta in zip(columnas, elegidos):
            i = opciones[etiqueta]
            columna.subheader(i.nombre)
            columna.metric("Precio", f"{(i.precio_objetivo or i.precio_anuncio):,.0f} €")
            columna.metric("Rentabilidad", f"{_rentabilidad(i):.2f} %")
            columna.metric("Score", f"{i.score_total:.1f}/100")
            columna.write(f"{i.localidad} · {i.habitaciones} hab. · {i.decision}")
