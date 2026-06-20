"""Pruebas del Investment Score."""

import pytest

from app.core.investment_score import PESOS, calcular_score


def test_score_perfecto() -> None:
    resultado = calcular_score({clave: 10 for clave in PESOS})
    assert resultado["score_total"] == 100
    assert resultado["clasificacion"] == "Oportunidad excelente"


def test_score_ponderado_y_validacion() -> None:
    datos = {clave: 8 for clave in PESOS}
    assert calcular_score(datos)["clasificacion"] == "Muy buena"
    datos["rentabilidad"] = 11
    with pytest.raises(ValueError):
        calcular_score(datos)
