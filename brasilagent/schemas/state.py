from typing import TypedDict, Optional, List

class BrasilAgentState(TypedDict):
    """Estado compartilhado entre todos os agentes."""
    pergunta: str
    intencao: Optional[str]
    dados_coletados: Optional[dict]
    analise: Optional[str]
    forecast: Optional[dict]
    relatorio: Optional[str]
    historico: List[str]
    erro: Optional[str]