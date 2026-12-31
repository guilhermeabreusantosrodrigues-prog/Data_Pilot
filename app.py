
import streamlit as st
import plotly.express as px
import pandas as pd

from src.metrics import (
    carregar_dados,
    filtrar_categoria,
    pedidos_concluidos,
    calcular_receita,
    contar_pedidos,
    calcular_ticket_medio,
    contar_clientes_unicos,
    calcular_taxa_cancelamento
)

from src.assistant import responder_pergunta


# =====================================================
# 1. CONFIGURAÇÃO
# =====================================================

st.set_page_config(
    page_title="Data Pilot | Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. IDENTIDADE VISUAL
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

.stApp {
    background: radial-gradient(circle at 10% 0%, #142A40, #091625 42%, #07111F 85%);
    font-family: 'DM Sans', sans-serif;
    color: #F0F5FC;
}

.block-container {
    max-width: 1500px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0C192A, #091321);
    border-right: 1px solid rgba(255,255,255,0.07);
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #C4D1E1 !important;
}

@keyframes fadeUp {
    from {
        opacity: 0;
        transform: translateY(14px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.hero {
    animation: fadeUp 0.7s ease both;
    margin-bottom: 30px;
}

.eyebrow {
    color: #5CE1CD;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
    margin-bottom: 12px;
}

.hero h1 {
    color: #F3F7FC;
    font-size: clamp(34px, 4vw, 48px);
    font-weight: 800;
    letter-spacing: -1.8px;
    margin: 0;
}

.hero h1 span {
    color: #5CE1CD;
}

.hero p {
    color: #91A2B8;
    font-size: 15px;
    margin-top: 12px;
}

.section-title {
    color: #F0F5FC;
    font-size: 20px;
    font-weight: 700;
    margin-top: 18px;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #91A2B8;
    font-size: 12px;
    margin-bottom: 18px;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #182B3F, #0D1C2D);
    border: 1px solid rgba(133,169,193,0.15);
    border-radius: 17px;
    padding: 21px 17px;
    min-height: 115px;
    animation: fadeUp 0.7s ease both;
    transition: transform 0.3s ease, border-color 0.3s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    border-color: rgba(92,225,205,0.55);
}

[data-testid="stMetricLabel"] p {
    color: #91A2B8 !important;
}

[data-testid="stMetricValue"] {
    color: #F2F7FC !important;
    font-weight: 800 !important;
    font-size: 23px !important;
}

[data-testid="stPlotlyChart"] {
    background: rgba(16,29,47,0.8);
    border: 1px solid rgba(133,169,193,0.14);
    border-radius: 17px;
    padding: 12px;
    animation: fadeUp 0.8s ease both;
}

.stSelectbox [data-baseweb="select"] > div {
    background-color: #14253A;
    border: 1px solid rgba(133,169,193,0.2);
    border-radius: 10px;
}

[data-testid="stChatMessage"] {
    border: 1px solid rgba(133,169,193,0.12);
    border-radius: 15px;
    background: rgba(16,29,47,0.78);
    padding: 15px;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    border: 1px solid rgba(92,225,205,0.25);
    border-radius: 15px;
}

[data-testid="stChatInput"]:focus-within {
    border-color: #5CE1CD;
    box-shadow: 0 0 18px rgba(92,225,205,0.10);
}

.stButton > button {
    border-radius: 10px;
    transition: all 0.25s ease;
}

.stButton > button:hover {
    border-color: #5CE1CD;
    transform: translateY(-2px);
}

hr {
    border-color: rgba(133,169,193,0.13);
    margin-top: 24px;
    margin-bottom: 24px;
}

.footer {
    color: #687D95;
    font-size: 11px;
    text-align: center;
    padding-top: 35px;
    letter-spacing: 1px;
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.01ms !important;
        transition-duration: 0.01ms !important;
    }
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. FUNÇÕES AUXILIARES
# =====================================================

def formatar_moeda(valor):

    return (
        f"R$ {valor:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


@st.cache_data
def carregar_base():

    return carregar_dados()


# =====================================================
# 4. CARREGAR DADOS
# =====================================================

try:

    df = carregar_base()

except Exception as erro:

    st.error(f"Erro ao carregar a base: {erro}")
    st.stop()


if df.empty:

    st.warning("A base de vendas está vazia.")
    st.stop()


# =====================================================
# 5. HISTÓRICO DO CHAT
# =====================================================

if "chat_history" not in st.session_state:

    st.session_state.chat_history = []


# =====================================================
# 6. MENU LATERAL
# =====================================================

with st.sidebar:

    st.markdown("""
<div style="padding: 20px 0 25px 0;">
<div style="font-size:28px;font-weight:800;color:#F0F5FC;">
DATA<span style="color:#5CE1CD;">PILOT</span>
</div>
<div style="color:#71869F;font-size:10px;letter-spacing:2px;">
SALES INTELLIGENCE
</div>
</div>
""", unsafe_allow_html=True)

    st.divider()

    st.markdown("### NAVEGAÇÃO")

    pagina = st.radio(
        "Escolha uma página",
        ["Dashboard", "Chat com dados"],
        label_visibility="collapsed"
    )

    st.divider()

    if pagina == "Dashboard":

        st.markdown("### ⚙️ Filtros")

        categorias = sorted(
            df["categoria"].dropna().astype(str).unique().tolist()
        )

        categoria = st.selectbox(
            "Categoria de produtos",
            ["Todas"] + categorias
        )

        st.divider()

        st.markdown("### 📊 Base de dados")
        st.caption(f"Registros: {len(df)}")
        st.caption(f"Categorias: {len(categorias)}")

    else:

        st.markdown("### 🤖 Assistente IA")

        st.caption(
            "Faça perguntas sobre vendas, receita, pedidos, "
            "clientes e cancelamentos."
        )

        if st.button(
            "Limpar conversa",
            width="stretch"
        ):

            st.session_state.chat_history = []
            st.rerun()

    st.divider()

    st.caption("DATA PILOT • VERSÃO 1.0")


# =====================================================
# 7. MENU 1 - DASHBOARD
# =====================================================

if pagina == "Dashboard":

    # CABEÇALHO

    st.markdown("""
<div class="hero">
<div class="eyebrow">BUSINESS INTELLIGENCE / VENDAS</div>
<h1>Visão geral<span>.</span></h1>
<p>Acompanhe o desempenho comercial, explore indicadores e descubra oportunidades.</p>
</div>
""", unsafe_allow_html=True)


    # MÉTRICAS

    receita = calcular_receita(df, categoria)

    pedidos = contar_pedidos(df, categoria)

    ticket = calcular_ticket_medio(df, categoria)

    clientes = contar_clientes_unicos(df, categoria)

    cancelamento = calcular_taxa_cancelamento(
        df,
        categoria
    )

    st.markdown(
        '<div class="section-title">Indicadores principais</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">Resumo da performance comercial</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Receita total", formatar_moeda(receita))
    col2.metric("Pedidos concluídos", pedidos)
    col3.metric("Ticket médio", formatar_moeda(ticket))
    col4.metric("Clientes únicos", clientes)
    col5.metric(
        "Cancelamentos",
        f"{cancelamento:.1f}%".replace(".", ",")
    )


    # PREPARAR GRÁFICOS

    vendas = pedidos_concluidos(
        df,
        categoria
    ).copy()

    vendas = vendas.dropna(subset=["data"])

    st.divider()

    st.markdown(
        '<div class="section-title">Performance de vendas</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">Receita mensal e desempenho geográfico</div>',
        unsafe_allow_html=True
    )

    grafico1, grafico2 = st.columns([1.6, 1])


    # GRÁFICO MENSAL

    with grafico1:

        if not vendas.empty:

            vendas["mes"] = (
                vendas["data"]
                .dt.to_period("M")
                .astype(str)
            )

            mensal = (
                vendas.groupby("mes", as_index=False)["receita"]
                .sum()
                .sort_values("mes")
            )

            fig = px.bar(
                mensal,
                x="mes",
                y="receita",
                labels={
                    "mes": "Mês",
                    "receita": "Receita"
                }
            )

            fig.update_traces(
                marker_color="#5CE1CD",
                hovertemplate=(
                    "<b>%{x}</b><br>"
                    "Receita: R$ %{y:,.2f}"
                    "<extra></extra>"
                )
            )

            fig.update_layout(
                title="Receita mensal",
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=15, r=15, t=55, b=15),
                showlegend=False
            )

            fig.update_xaxes(
                showgrid=False,
                title=None
            )

            fig.update_yaxes(
                title=None,
                tickprefix="R$ ",
                gridcolor="rgba(145,162,184,0.12)"
            )

            st.plotly_chart(
                fig,
                width="stretch",
                config={"displayModeBar": False}
            )

        else:

            st.info("Não existem vendas para apresentar.")


    # GRÁFICO DE CIDADES

    with grafico2:

        cidades = (
            vendas.groupby("cidade", as_index=False)["receita"]
            .sum()
            .sort_values("receita", ascending=False)
            .head(5)
            .sort_values("receita")
        )

        if not cidades.empty:

            fig_cidades = px.bar(
                cidades,
                x="receita",
                y="cidade",
                orientation="h",
                labels={
                    "cidade": "Cidade",
                    "receita": "Receita"
                }
            )

            fig_cidades.update_traces(
                marker_color="#769BFA",
                hovertemplate=(
                    "<b>%{y}</b><br>"
                    "Receita: R$ %{x:,.2f}"
                    "<extra></extra>"
                )
            )

            fig_cidades.update_layout(
                title="Top 5 cidades",
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=55, b=15),
                showlegend=False
            )

            fig_cidades.update_xaxes(
                title=None,
                tickprefix="R$ ",
                gridcolor="rgba(145,162,184,0.12)"
            )

            fig_cidades.update_yaxes(
                title=None,
                showgrid=False
            )

            st.plotly_chart(
                fig_cidades,
                width="stretch",
                config={"displayModeBar": False}
            )

        else:

            st.info("Não existem cidades para apresentar.")


    # TABELA

    st.divider()

    st.markdown(
        '<div class="section-title">Explorar transações</div>',
        unsafe_allow_html=True
    )

    with st.expander("Visualizar base de vendas"):

        st.dataframe(
            filtrar_categoria(df, categoria),
            width="stretch",
            hide_index=True
        )

    st.markdown(
        '<div class="footer">DATA PILOT · SALES INTELLIGENCE · PYTHON</div>',
        unsafe_allow_html=True
    )


# =====================================================
# 8. MENU 2 - CHAT INTELIGENTE
# =====================================================

elif pagina == "Chat com dados":

    st.markdown("""
<div class="hero">
<div class="eyebrow">ARTIFICIAL INTELLIGENCE / DATA ANALYSIS</div>
<h1>Converse com seus dados<span>.</span></h1>
<p>Pergunte em português. O Data Pilot consulta as funções Python e explica os resultados.</p>
</div>
""", unsafe_allow_html=True)


    # APRESENTAÇÃO

    st.markdown("""
<div style="
background:linear-gradient(135deg,#142B3C,#102033);
border:1px solid rgba(92,225,205,0.20);
border-radius:16px;
padding:18px;
margin-bottom:20px;">
<div style="color:#5CE1CD;font-weight:700;font-size:15px;">
✦ Assistente Data Pilot
</div>
<div style="color:#A9BBD0;font-size:13px;margin-top:7px;">
O Python realiza os cálculos. A inteligência artificial seleciona
as ferramentas e apresenta as respostas.
</div>
</div>
""", unsafe_allow_html=True)


    # PERGUNTAS DE EXEMPLO

    with st.expander("Ver exemplos de perguntas"):

        st.markdown("""
- Qual foi a receita total da loja?
- Quantos pedidos foram concluídos?
- Qual foi o ticket médio?
- Quantos clientes únicos compraram?
- Qual foi a taxa de cancelamento?
- Quanto a categoria Eletrônicos faturou?
- Quantos clientes compraram produtos de Acessórios?
""")


    # HISTÓRICO DA CONVERSA

    for mensagem in st.session_state.chat_history:

        with st.chat_message(mensagem["role"]):

            st.markdown(mensagem["content"])


    # CAMPO DE PERGUNTA

    pergunta = st.chat_input(
        "Pergunte alguma coisa sobre as vendas..."
    )


    if pergunta:

        # Salvar a pergunta do usuário.
        historico_anterior = st.session_state.chat_history.copy()

        st.session_state.chat_history.append({
            "role": "user",
            "content": pergunta
        })

        with st.chat_message("user"):

            st.markdown(pergunta)


        # Consultar o agente de IA.

        with st.chat_message("assistant"):

            with st.spinner(
                "Analisando os dados e selecionando a ferramenta..."
            ):

                try:

                    resposta = responder_pergunta(
                        pergunta,
                        historico=historico_anterior
                    )

                    st.markdown(resposta)

                except Exception as erro:

                    resposta = (
                        "Não consegui consultar os dados neste momento. "
                        "Verifique a conexão com o OpenRouter e tente novamente."
                    )

                    st.error(resposta)

                    st.caption(
                        f"Detalhe técnico: {type(erro).__name__}: {erro}"
                    )


        # Salvar a resposta.

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": resposta
        })


    # RODAPÉ DO CHAT

    st.divider()

    st.caption(
        "Data Pilot AI | Respostas numéricas baseadas "
        "nas ferramentas Python da aplicação."
    )
