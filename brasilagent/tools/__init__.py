from brasilagent.tools.ibge import buscar_pib_ibge, buscar_populacao_ibge
from brasilagent.tools.bcb import buscar_selic, buscar_ipca

TODAS_TOOLS = [
    buscar_pib_ibge,
    buscar_populacao_ibge,
    buscar_selic,
    buscar_ipca,
]