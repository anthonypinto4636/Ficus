"""Formulario explicable de Investment Score."""

import streamlit as st

from app.core.investment_score import ETIQUETAS, PESOS, calcular_score
from app.db.repository import InmuebleData, actualizar_inmueble, listar_inmuebles


def render() -> None:
    """Puntúa los ocho bloques y permite asignar el resultado a un inmueble."""
    st.title("Investment Score")
    st.write("Puntúa cada bloque de 0 a 10. La rentabilidad tiene el mayor peso (20 %).")
    datos = {}
    columnas = st.columns(2)
    for indice, (clave, peso) in enumerate(PESOS.items()):
        datos[clave] = columnas[indice % 2].slider(f"{ETIQUETAS[clave]} ({peso:.0%})", 0.0, 10.0, 5.0, 0.5)
    resultado = calcular_score(datos)
    c1, c2 = st.columns(2)
    c1.metric("Score total", f"{resultado['score_total']:.1f}/100")
    c2.metric("Clasificación", resultado["clasificacion"])
    st.info(resultado["recomendacion"])
    grafico = {ETIQUETAS[clave]: valor for clave, valor in datos.items()}
    try:
        import plotly.express as px
        figura = px.bar(x=list(grafico.keys()), y=list(grafico.values()), range_y=[0, 10],
                        labels={"x": "Bloque", "y": "Puntuación"})
        st.plotly_chart(figura, width="stretch")
    except ImportError:
        st.bar_chart(grafico)
    inmuebles = listar_inmuebles()
    if inmuebles:
        opciones = {f"#{i.id} · {i.nombre}": i for i in inmuebles}
        inmueble = opciones[st.selectbox("Asignar resultado a inmueble", opciones)]
        if st.button("Guardar Investment Score", type="primary"):
            datos_inmueble = InmuebleData.model_validate(inmueble).model_copy(update={
                "score_total": resultado["score_total"], "decision": resultado["clasificacion"]})
            actualizar_inmueble(inmueble.id, datos_inmueble)
            st.success("Score guardado en el inmueble.")
