from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from brasilagent.schemas.state import BrasilAgentState
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0,
)

SYSTEM_PROMPT = """Você é um supervisor de análise de dados públicos brasileiros.
Dado uma pergunta, classifique a intenção em EXATAMENTE uma dessas categorias:

- "ingest": buscar dados históricos reais de APIs (IBGE, BCB, IPEA).
  Exemplos: taxa Selic em 2024, PIB do Brasil em 2023, inflação no ano passado,
  população brasileira, dólar hoje, dados históricos de qualquer indicador.

- "forecast": fazer previsão ou projeção FUTURA de algum indicador.
  Exemplos: prever IPCA nos próximos meses, projeção do PIB para 2026,
  estimativa futura de qualquer variável.

- "analysis": analisar, comparar ou explicar dados que já foram coletados.
  Exemplos: comparar Selic com inflação, analisar tendência do PIB,
  explicar variação cambial.

- "report": gerar um relatório consolidado, resumo ou panorama geral.
  Exemplos: relatório da economia brasileira, resumo dos indicadores.

Regra principal: se a pergunta é sobre dados passados ou atuais → "ingest".
Se é sobre o futuro → "forecast".

Responda APENAS com a palavra da categoria, nada mais."""

def supervisor_node(state: BrasilAgentState) -> dict:
    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=state["pergunta"]),
    ]
    response = llm.invoke(messages)
    intencao = response.content.strip().lower()

    return {
        "intencao": intencao,
        "historico": state.get("historico", []) + [f"Supervisor → {intencao}"],
    }