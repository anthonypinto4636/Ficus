from app.core.presupuesto import calcular_presupuesto


def test_presupuesto_mensual():
    r=calcular_presupuesto(1710,600,310,650,650,6500,12000)
    assert r["porcentaje_ahorro"] > 35
    assert r["desviacion_mensual"] == 0
    assert r["meses_hasta_objetivo"] == 8.5
