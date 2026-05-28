import httpx
from langchain_core.tools import tool

IBGE_BASE = "https://servicodados.ibge.gov.br/api/v3/agregados"

@tool
def buscar_pib_ibge(ano: int) -> dict:
    """
    Busca o PIB do Brasil para um ano específico no IBGE SIDRA.
    Use quando o usuário perguntar sobre PIB, produto interno bruto ou crescimento econômico.
    """
    url = f"{IBGE_BASE}/6784/periodos/{ano}/variaveis/9808"
    params = {"localidades": "N1[all]", "classificacao": "11255[all]"}
    try:
        response = httpx.get(url, params=params, timeout=10)
        response.raise_for_status()
        return {"fonte": "IBGE SIDRA", "ano": ano, "dados": response.json()}
    except Exception as e:
        return {"erro": str(e), "fonte": "IBGE SIDRA"}

@tool
def buscar_populacao_ibge(ano: int) -> dict:
    """
    Busca a população total do Brasil para um ano específico no IBGE.
    Use quando o usuário perguntar sobre população, habitantes ou crescimento demográfico.
    """
    url = f"{IBGE_BASE}/6579/periodos/{ano}/variaveis/9324"
    params = {"localidades": "N1[all]"}
    try:
        response = httpx.get(url, params=params, timeout=10)
        response.raise_for_status()
        return {"fonte": "IBGE SIDRA", "ano": ano, "dados": response.json()}
    except Exception as e:
        return {"erro": str(e), "fonte": "IBGE SIDRA"}