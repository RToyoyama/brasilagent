import httpx
from langchain_core.tools import tool

BCB_BASE = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"

CODIGOS_BCB = {
    "selic": 432,
    "ipca": 433,
    "dolar": 1,
    "igpm": 189,
}

@tool
def buscar_selic(data_inicio: str, data_fim: str) -> dict:
    """
    Busca a taxa Selic no período especificado. Datas no formato DD/MM/AAAA.
    Use quando o usuário perguntar sobre juros, Selic ou taxa básica de juros.
    """
    url = BCB_BASE.format(codigo=CODIGOS_BCB["selic"])
    params = {"formato": "json", "dataInicial": data_inicio, "dataFinal": data_fim}
    try:
        response = httpx.get(url, params=params, timeout=10)
        response.raise_for_status()
        return {"fonte": "BCB SGS", "serie": "Selic", "dados": response.json()}
    except Exception as e:
        return {"erro": str(e), "fonte": "BCB SGS"}

@tool
def buscar_ipca(data_inicio: str, data_fim: str) -> dict:
    """
    Busca o IPCA (inflação) no período especificado. Datas no formato DD/MM/AAAA.
    Use quando o usuário perguntar sobre inflação, IPCA ou preços.
    """
    url = BCB_BASE.format(codigo=CODIGOS_BCB["ipca"])
    params = {"formato": "json", "dataInicial": data_inicio, "dataFinal": data_fim}
    try:
        response = httpx.get(url, params=params, timeout=10)
        response.raise_for_status()
        return {"fonte": "BCB SGS", "serie": "IPCA", "dados": response.json()}
    except Exception as e:
        return {"erro": str(e), "fonte": "BCB SGS"}