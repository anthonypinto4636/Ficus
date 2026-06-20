"""Pruebas del motor de rentabilidad."""

import pytest

from app.core.rentabilidad import (
    cashflow_mensual, clasificar_rentabilidad, gastos_anuales,
    inversion_total, rentabilidad_bruta, rentabilidad_neta,
)


def test_calcula_rentabilidades() -> None:
    gastos = gastos_anuales(300, 40, 240, 600, 0)
    inversion = inversion_total(50_000, 4_000, 1_000, 5_000)
    assert rentabilidad_bruta(7_200, 50_000) == pytest.approx(14.4)
    assert rentabilidad_neta(7_200, gastos, inversion) == pytest.approx(9.3)


def test_cashflow_y_clasificacion() -> None:
    flujo = cashflow_mensual(600, 220, 40, 0, 50)
    assert flujo == 290
    assert clasificar_rentabilidad(8, flujo) == "Interesante"
    assert clasificar_rentabilidad(8, -1) == "Débil"
