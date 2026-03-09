import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sistema de PDI", layout="wide")

st.title("📈 Sistema de Plano de Desenvolvimento Individual")

# -------------------------
# Banco de dados simples
# -------------------------

if "colaboradores" not in st.session_state:
    st.session_state.colaboradores = []

if "pdis" not in st.session_state:
    st.session_state.pdis = []

# -------------------------
# MENU
# -------------------------

menu = st.sidebar.selectbox(
    "Menu",
    ["Cadastrar Colaborador", "Criar PDI", "Dashboard"]
)

# -------------------------
# CADASTRO
# -------------------------

if menu == "Cadastrar Colaborador":

    st.header("Cadastro de Colaborador")

    nome = st.text_input("Nome")
    cargo = st.text_input("Cargo")
    area = st.text_input("Área")

    if st.button("Cadastrar"):

        colaborador = {
            "nome": nome,
            "cargo": cargo,
            "area": area
        }

        st.session_state.colaboradores.append(colaborador)

        st.success("Colaborador cadastrado!")

    if st.session_state.colaboradores:
        df = pd.DataFrame(st.session_state.colaboradores)
        st.dataframe(df)

# -------------------------
# CRIAR PDI
# -------------------------

elif menu == "Criar PDI":

    st.header("Criar Plano de Desenvolvimento")

    if not st.session_state.colaboradores:
        st.warning("Cadastre um colaborador primeiro")

    else:

        nomes = [c["nome"] for c in st.session_state.colaboradores]

        colaborador = st.selectbox("Colaborador", nomes)

        competencia = st.selectbox(
            "Competência",
            [
                "Fundamentos de Teste de Software",
                "Testes Manuais",
                "Automação de Testes",
                "Testes de API",
                "CI/CD"
            ]
        )

        objetivo = st.text_area("Objetivo")

        prazo = st.selectbox(
            "Prazo",
            ["1 mês", "2 meses", "3 meses", "4 meses", "6 meses"]
        )

        progresso = st.slider("Progresso (%)", 0, 100)

        if st.button("Salvar PDI"):

            pdi = {
                "colaborador": colaborador,
                "competencia": competencia,
                "objetivo": objetivo,
                "prazo": prazo,
                "progresso": progresso
            }

            st.session_state.pdis.append(pdi)

            st.success("PDI criado com sucesso!")

# -------------------------
# DASHBOARD
# -------------------------

elif menu == "Dashboard":

    st.header("Dashboard de Desenvolvimento")

    if not st.session_state.pdis:
        st.info("Nenhum PDI criado ainda.")

    else:

        df = pd.DataFrame(st.session_state.pdis)

        st.dataframe(df)

        st.subheader("Progresso por Competência")

        chart = df.groupby("competencia")["progresso"].mean()

        st.bar_chart(chart)