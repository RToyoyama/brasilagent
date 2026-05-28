from langgraph.graph import StateGraph, END
from brasilagent.schemas.state import BrasilAgentState
from brasilagent.agents.supervisor import supervisor_node
from brasilagent.agents.ingest import ingest_node
from brasilagent.agents.analysis import analysis_node
from brasilagent.agents.forecast import forecast_node
from brasilagent.agents.report import report_node

def rotear_supervisor(state: BrasilAgentState) -> str:
    """Lê a intenção do State e decide o próximo nó."""
    intencao = state.get("intencao", "ingest")
    mapeamento = {
        "ingest":    "ingest",
        "analysis":  "analysis",
        "forecast":  "forecast",
        "report":    "report",
    }
    return mapeamento.get(intencao, "ingest")

def rotear_pos_ingest(state: BrasilAgentState) -> str:
    """Após coletar dados: se deu erro vai pro report, senão analisa."""
    if state.get("erro"):
        return "report"
    return "analysis"

def criar_grafo():
    graph = StateGraph(BrasilAgentState)

    # Registrar nós
    graph.add_node("supervisor", supervisor_node)
    graph.add_node("ingest",     ingest_node)
    graph.add_node("analysis",   analysis_node)
    graph.add_node("forecast",   forecast_node)
    graph.add_node("report",     report_node)

    # Entrada
    graph.set_entry_point("supervisor")

    # Edges condicionais
    graph.add_conditional_edges("supervisor", rotear_supervisor)
    graph.add_conditional_edges("ingest",     rotear_pos_ingest)

    # Edges fixos
    graph.add_edge("analysis", "report")
    graph.add_edge("forecast",  "report")
    graph.add_edge("report",    END)

    return graph.compile()

app = criar_grafo()