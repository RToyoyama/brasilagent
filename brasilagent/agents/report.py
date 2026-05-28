from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from brasilagent.schemas.state import BrasilAgentState
from dotenv import load_dotenv
from datetime import datetime
import os
import json

load_dotenv()

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.3,
)

SYSTEM_PROMPT = """Você é um redator de relatórios econômicos sobre o Brasil.
Monte um relatório final em Markdown com base nas informações fornecidas.

O relatório deve ter esta estrutura:
# Relatório: [título baseado na pergunta]
**Data:** [data atual]

## Pergunta
[pergunta original]

## Análise
[análise fornecida ou gerada]

## Conclusão
[2-3 frases resumindo o que o leitor deve concluir]

Responda apenas com o Markdown, sem texto adicional."""

def report_node(state: BrasilAgentState) -> dict:
    contexto = {
        "pergunta": state.get("pergunta", ""),
        "analise": state.get("analise", ""),
        "forecast": state.get("forecast", {}),
        "data": datetime.now().strftime("%d/%m/%Y"),
    }

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=json.dumps(contexto, ensure_ascii=False, indent=2)),
    ]

    response = llm.invoke(messages)

    return {
        "relatorio": response.content,
        "historico": state.get("historico", []) + ["Report → relatório gerado"],
    }