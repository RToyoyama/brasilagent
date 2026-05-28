from brasilagent.schemas.state import BrasilAgentState

def forecast_node(state: BrasilAgentState) -> dict:
    """Placeholder — forecast real na Fase 4."""
    return {
        "forecast": {"status": "placeholder"},
        "historico": state.get("historico", []) + ["Forecast → placeholder"],
    }