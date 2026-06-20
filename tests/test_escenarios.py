from app.core.hipotecas import comparar_escenarios


def test_compara_27_escenarios():
    resultado=comparar_escenarios(50_000,1710,20_000)
    assert len(resultado["escenarios"]) == 27
    assert resultado["recomendado"]["financiacion"] == 80
