from brasilagent.graph.pipeline import app, rotear_supervisor, rotear_pos_ingest

def _estado_base(pergunta: str) -> dict:
    return {
        "pergunta": pergunta,
        "intencao": None,
        "dados_coletados": None,
        "analise": None,
        "forecast": None,
        "relatorio": None,
        "historico": [],
        "erro": None,
    }

def test_roteamento_supervisor_ingest():
    state = {**_estado_base(""), "intencao": "ingest"}
    assert rotear_supervisor(state) == "ingest"

def test_roteamento_supervisor_forecast():
    state = {**_estado_base(""), "intencao": "forecast"}
    assert rotear_supervisor(state) == "forecast"

def test_roteamento_pos_ingest_sem_erro():
    state = {**_estado_base(""), "erro": None}
    assert rotear_pos_ingest(state) == "analysis"

def test_roteamento_pos_ingest_com_erro():
    state = {**_estado_base(""), "erro": "API fora do ar"}
    assert rotear_pos_ingest(state) == "report"

def test_grafo_completo_retorna_relatorio():
    resultado = app.invoke(_estado_base("Qual foi a taxa Selic em janeiro de 2024?"))
    assert resultado["relatorio"] is not None
    assert len(resultado["historico"]) >= 3