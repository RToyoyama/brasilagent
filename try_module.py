from brasilagent.graph.pipeline import app

resultado = app.invoke({
    "pergunta": "Qual foi a taxa Selic em janeiro de 2024?",
    "intencao": None,
    "dados_coletados": None,
    "analise": None,
    "forecast": None,
    "relatorio": None,
    "historico": [],
    "erro": None,
})

print("=== HISTÓRICO ===")
for passo in resultado["historico"]:
    print(f"  {passo}")

print("\n=== ANÁLISE ===")
print(resultado["analise"])

print("\n=== RELATÓRIO ===")
print(resultado["relatorio"])