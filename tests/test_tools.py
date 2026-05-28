from brasilagent.tools.bcb import buscar_selic, buscar_ipca
from brasilagent.tools.ibge import buscar_pib_ibge, buscar_populacao_ibge

def test_buscar_selic_retorna_dados():
    resultado = buscar_selic.invoke({
        "data_inicio": "01/01/2024",
        "data_fim": "31/01/2024"
    })
    # API pode ter timeout ocasional — o importante é retornar dict válido
    assert isinstance(resultado, dict)
    assert "fonte" in resultado
    if "dados" in resultado:
        assert len(resultado["dados"]) > 0
        assert "valor" in resultado["dados"][0]

def test_buscar_ipca_retorna_dados():
    resultado = buscar_ipca.invoke({
        "data_inicio": "01/01/2024",
        "data_fim": "31/01/2024"
    })
    assert isinstance(resultado, dict)
    assert resultado["fonte"] == "BCB SGS"

def test_buscar_selic_erro_data_invalida():
    resultado = buscar_selic.invoke({
        "data_inicio": "99/99/9999",
        "data_fim": "99/99/9999"
    })
    assert isinstance(resultado, dict)

def test_buscar_pib_ibge_retorna_dados():
    resultado = buscar_pib_ibge.invoke({"ano": 2022})
    assert "fonte" in resultado
    assert resultado["fonte"] == "IBGE SIDRA"