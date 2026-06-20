from app.core.investment_score import PESOS_V2, calcular_score_v2


def test_score_v2_devuelve_diagnostico():
    datos={clave: 8 for clave in PESOS_V2}
    datos["riesgo_legal_fiscal"]=4
    resultado=calcular_score_v2(datos)
    assert resultado["score_total"] == 76
    assert "Riesgo legal/fiscal" in resultado["puntos_debiles"]
    assert resultado["accion_recomendada"] == "Negociar"
