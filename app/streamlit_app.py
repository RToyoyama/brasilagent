import streamlit as st
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from brasilagent.graph.pipeline import app

# ── Configuração da página ──────────────────────────────────────────
st.set_page_config(
    page_title="BrasilAgent",
    page_icon="🇧🇷",
    layout="wide",
)

st.title("🇧🇷 BrasilAgent")
st.caption("Análise de dados públicos brasileiros com IA — IBGE · BCB · IPEA")

# ── Exemplos de perguntas ───────────────────────────────────────────
st.markdown("**Exemplos de perguntas:**")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📈 Taxa Selic em 2024"):
        st.session_state.pergunta = "Qual foi a taxa Selic em janeiro de 2024?"

with col2:
    if st.button("💰 Inflação recente"):
        st.session_state.pergunta = "Como estava o IPCA em junho de 2023?"

with col3:
    if st.button("📊 Relatório econômico"):
        st.session_state.pergunta = "Gere um relatório sobre a economia brasileira"

# ── Input do usuário ────────────────────────────────────────────────
pergunta = st.text_input(
    "Faça sua pergunta:",
    value=st.session_state.get("pergunta", ""),
    placeholder="Ex: Qual foi a taxa Selic em janeiro de 2024?",
)

if st.button("🔍 Analisar", type="primary", disabled=not pergunta):
    estado_inicial = {
        "pergunta": pergunta,
        "intencao": None,
        "dados_coletados": None,
        "analise": None,
        "forecast": None,
        "relatorio": None,
        "historico": [],
        "erro": None,
    }

    with st.spinner("Analisando..."):
        resultado = app.invoke(estado_inicial)

    # ── Resultado ───────────────────────────────────────────────────
    st.divider()

    # Pipeline executado
    st.markdown("#### 🔄 Pipeline executado")
    for passo in resultado["historico"]:
        st.markdown(f"- {passo}")

    st.divider()

    # Relatório final
    if resultado.get("relatorio"):
        st.markdown(resultado["relatorio"])

    # Análise (expansível)
    if resultado.get("analise"):
        with st.expander("📋 Ver análise detalhada"):
            st.markdown(resultado["analise"])

    # Dados brutos (expansível)
    if resultado.get("dados_coletados"):
        with st.expander("🗄️ Ver dados brutos da API"):
            st.json(resultado["dados_coletados"])