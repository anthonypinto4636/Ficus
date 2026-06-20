from app.core.financiero import PerfilFinanciero, analizar_perfil, capacidad_hipotecaria


def test_perfil_financiero_avanzado():
    resultado=analizar_perfil(PerfilFinanciero())
    assert resultado["colchon_seguridad_meses"] > 10
    assert 100_000 < capacidad_hipotecaria(1710) < 130_000
