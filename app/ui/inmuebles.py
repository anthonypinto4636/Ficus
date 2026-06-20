"""Alta, consulta y eliminación de inmuebles."""

import streamlit as st
from pydantic import ValidationError

from app.db.repository import cargar_datos_demo, crear_inmueble, eliminar_inmueble, listar_inmuebles
from app.exporters.excel_exporter import inmuebles_excel_bytes


def _tabla(inmuebles):
    return [{
        "ID": i.id, "Nombre": i.nombre, "Localidad": i.localidad, "Provincia": i.provincia,
        "Precio": i.precio_anuncio, "Habitaciones": i.habitaciones,
        "Alquiler estimado": i.alquiler_estimado_mensual, "Score": i.score_total,
        "Decisión": i.decision,
    } for i in inmuebles]


def render() -> None:
    """Renderiza el formulario y la cartera guardada."""
    st.title("Inmuebles")
    with st.expander("Añadir inmueble", expanded=not listar_inmuebles()):
        with st.form("form_inmueble", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            nombre = c1.text_input("Nombre *")
            localidad = c2.text_input("Localidad")
            provincia = c3.text_input("Provincia", value="Burgos")
            tipo = c1.selectbox("Tipo", ("Casa", "Piso", "Dúplex", "Vivienda", "Otro"))
            link = c2.text_input("Enlace del anuncio")
            estado = c3.selectbox("Estado", ("Por revisar", "Buen estado", "A reformar", "Reformado"))
            precio_anuncio = c1.number_input("Precio anuncio (€)", min_value=0.0, step=1_000.0)
            precio_objetivo = c2.number_input("Precio objetivo (€)", min_value=0.0, step=1_000.0)
            precio_maximo = c3.number_input("Precio máximo (€)", min_value=0.0, step=1_000.0)
            metros = c1.number_input("Metros²", min_value=0.0)
            habitaciones = c2.number_input("Habitaciones", min_value=0, step=1)
            banos = c3.number_input("Baños", min_value=0, step=1)
            calefaccion = c1.text_input("Calefacción")
            reforma = c2.number_input("Reforma estimada (€)", min_value=0.0)
            alquiler = c3.number_input("Alquiler estimado/mes (€)", min_value=0.0)
            ibi = c1.number_input("IBI anual (€)", min_value=0.0)
            comunidad = c2.number_input("Comunidad mensual (€)", min_value=0.0)
            seguro = c3.number_input("Seguro anual (€)", min_value=0.0)
            suministros = c1.number_input("Suministros mensuales (€)", min_value=0.0)
            observaciones = st.text_area("Observaciones")
            guardar = st.form_submit_button("Guardar inmueble", type="primary")
        if guardar:
            try:
                crear_inmueble({
                    "nombre": nombre, "link": link or None, "localidad": localidad,
                    "provincia": provincia, "tipo": tipo, "precio_anuncio": precio_anuncio,
                    "precio_objetivo": precio_objetivo, "precio_maximo": precio_maximo,
                    "metros": metros, "habitaciones": habitaciones, "banos": banos,
                    "estado": estado, "calefaccion": calefaccion or None,
                    "reforma_estimada": reforma, "ibi_anual": ibi,
                    "comunidad_mensual": comunidad, "seguro_anual": seguro,
                    "alquiler_estimado_mensual": alquiler,
                    "suministros_estimados_mensual": suministros,
                    "observaciones": observaciones or None,
                })
                st.success("Inmueble guardado correctamente.")
                st.rerun()
            except ValidationError as error:
                st.error(f"Revisa los datos: {error.errors()[0]['msg']}")
            except Exception as error:
                st.error(f"No se pudo guardar el inmueble: {error}")

    inmuebles = listar_inmuebles()
    a1, a2 = st.columns(2)
    if a1.button("Cargar datos demo"):
        creados = cargar_datos_demo()
        st.success(f"Se añadieron {creados} inmuebles demo.")
        st.rerun()
    if inmuebles:
        a2.download_button("Exportar inmuebles a Excel", inmuebles_excel_bytes(inmuebles),
                           "inmuebles_ficus.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
        st.dataframe(_tabla(inmuebles), width="stretch", hide_index=True)
        opciones = {f"#{i.id} · {i.nombre}": i for i in inmuebles}
        seleccionado = opciones[st.selectbox("Ver detalle", opciones)]
        st.write({campo: getattr(seleccionado, campo) for campo in (
            "nombre", "link", "localidad", "provincia", "tipo", "precio_anuncio",
            "precio_objetivo", "precio_maximo", "metros", "habitaciones", "banos",
            "estado", "calefaccion", "reforma_estimada", "ibi_anual", "comunidad_mensual",
            "seguro_anual", "alquiler_estimado_mensual", "observaciones", "score_total", "decision")})
        if st.button("Eliminar inmueble", type="secondary"):
            if eliminar_inmueble(seleccionado.id):
                st.success("Inmueble eliminado.")
                st.rerun()
            st.error("No se encontró el inmueble.")
    else:
        st.info("Todavía no hay inmuebles guardados.")
