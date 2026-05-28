from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from brasilagent.schemas.state import BrasilAgentState
from brasilagent.tools import TODAS_TOOLS
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0,
).bind_tools(TODAS_TOOLS)

SYSTEM_PROMPT = """Você é um agente de coleta de dados públicos brasileiros.
Use as ferramentas disponíveis para buscar os dados solicitados.
Sempre use o ano atual se não especificado. Datas no formato DD/MM/AAAA."""

def ingest_node(state: BrasilAgentState) -> dict:
    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=state["pergunta"]),
    ]
    response = llm.invoke(messages)

    dados_coletados = {}
    if response.tool_calls:
        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            for tool in TODAS_TOOLS:
                if tool.name == tool_name:
                    resultado = tool.invoke(tool_args)
                    dados_coletados[tool_name] = resultado
                    break

    return {
        "dados_coletados": dados_coletados,
        "historico": state.get("historico", []) + [f"Ingest → {list(dados_coletados.keys())}"],
    }