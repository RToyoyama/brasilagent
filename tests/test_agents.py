from brasilagent.agents.supervisor import supervisor_node

def _invocar_supervisor(pergunta: str) -> str:
    state = {
        "pergunta": pergunta,
        "intencao": None,
        "dados_coletados": None,
        "analise": None,
        "forecast": None,
        "relatorio": None,
        "historico": [],
        "erro": None,
    }
    resultado = supervisor_node(state)
    return resultado["intencao"]

def test_supervisor_detecta_ingest():
    intencao = _invocar_supervisor("Qual foi a taxa Selic em janeiro de 2024?")
    assert intencao == "ingest"

def test_supervisor_detecta_forecast():
    intencao = _invocar_supervisor("Faça uma previsão do IPCA para os próximos 6 meses")
    assert intencao == "forecast"

def test_supervisor_detecta_report():
    intencao = _invocar_supervisor("Gere um relatório sobre a economia brasileira")
    assert intencao == "report"

def test_supervisor_retorna_historico():
    state = {
        "pergunta": "Qual o PIB do Brasil?",
        "intencao": None,
        "dados_coletados": None,
        "analise": None,
        "forecast": None,
        "relatorio": None,
        "historico": [],
        "erro": None,
    }
    resultado = supervisor_node(state)
    assert len(resultado["historico"]) == 1
    assert "Supervisor →" in resultado["historico"][0]