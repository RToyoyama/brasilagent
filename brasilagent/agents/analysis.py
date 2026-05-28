from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from brasilagent.schemas.state import BrasilAgentState
from dotenv import load_dotenv
import os
import json

load_dotenv()

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.3,
)

SYSTEM_PROMPT = """Você é um analista econômico especializado em dados públicos brasileiros.
Receberá dados brutos de APIs (IBGE, BCB, IPEA) e deve gerar uma análise clara e objetiva.

Sua análise deve:
- Identificar os valores principais (mínimo, máximo, média, tendência)
- Contextualizar o que esses números significam para a economia brasileira
- Ser escrita em português, de forma clara para qualquer leitor
- Ter no máximo 3 parágrafos

Responda apenas com a análise, sem introduções como "Aqui está a análise"."""

def resumir_dados(dados: dict, max_registros: int = 10) -> dict:
    """Trunca listas longas de dados para não estourar o limite de tokens."""
    resumo = {}
    for chave, valor in dados.items():
        if isinstance(valor, dict) and "dados" in valor:
            registros = valor["dados"]
            if isinstance(registros, list) and len(registros) > max_registros:
                valor = {
                    **valor,
                    "dados": registros[:5] + registros[-5:],  # primeiros e últimos 5
                    "total_registros": len(registros),
                    "nota": f"Mostrando 10 de {len(registros)} registros"
                }
        resumo[chave] = valor
    return resumo

def analysis_node(state: BrasilAgentState) -> dict:
    dados = state.get("dados_coletados", {})

    if not dados:
        return {
            "analise": "Nenhum dado disponível para análise.",
            "historico": state.get("historico", []) + ["Analysis → sem dados"],
        }

    # Truncar antes de mandar pro LLM
    dados_resumidos = resumir_dados(dados)

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=f"""
Pergunta original: {state['pergunta']}

Dados coletados:
{json.dumps(dados_resumidos, ensure_ascii=False, indent=2)}

Gere a análise desses dados.
"""),
    ]

    response = llm.invoke(messages)

    return {
        "analise": response.content,
        "historico": state.get("historico", []) + ["Analysis → análise gerada"],
    }