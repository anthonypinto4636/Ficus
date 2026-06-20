"""Pruebas del motor hipotecario."""

import pytest

from app.core.hipotecas import (
    calcular_cuota, calcular_entrada, calcular_importe_financiado,
    calcular_intereses_totales, calcular_meses_colchon, calcular_ratio_endeudamiento,
    recomendar_hipoteca,
)


def test_calcula_cuota_hipotecaria_basica() -> None:
    assert calcular_cuota(100_000, 3, 30) == pytest.approx(421.60, abs=0.01)


def test_desglose_financiacion_e_intereses() -> None:
    assert calcular_importe_financiado(50_000, 97.5) == 48_750
    assert calcular_entrada(50_000, 97.5) == 1_250
    assert calcular_intereses_totales(48_750, 3.5, 30) > 30_000


def test_ratio_colchon_y_recomendacion() -> None:
    cuota = calcular_cuota(48_750, 3.5, 30)
    ratio = calcular_ratio_endeudamiento(cuota, 1_710)
    assert ratio < 25
    assert calcular_meses_colchon(4_750, 600, cuota) > 5
    assert recomendar_hipoteca(ratio, 4_750) == "Viable"
    assert recomendar_hipoteca(20, -1) == "No recomendable"
