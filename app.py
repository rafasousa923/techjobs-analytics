
import streamlit as st
import plotly.express as px

from ai import analisar_vaga
from automation import atualizar_banco

from analysis import (
    carregar_dados,
    limpar_dados,
    vagas_por_categoria,
    ranking_empresas,
    total_empresas,
    vagas_por_localizacao,
    ranking_tecnologias,
    vagas_por_dia
)


st.set_page_config(
    page_title="TechJobs Analytics",
    page_icon="📊",
    layout="wide"
)


@st.cache_data(ttl=300)
def obter_dados():
    df = carregar_dados()
    return limpar_dados(df)

st.title("📊 TechJobs Analytics")
st.write("Análise de vagas remotas de tecnologia.")

st.caption("Fonte dos dados: Remotive")

st.sidebar.header("Atualização dos dados")

if st.sidebar.button("Atualizar vagas"):

    with st.spinner("Coletando novas vagas..."):

        sucesso = atualizar_banco()

        if sucesso:
            obter_dados.clear()

            st.sidebar.success(
                "Banco atualizado com sucesso!"
            )

        else:
            st.sidebar.error(
                "Não foi possível atualizar o banco."
            )

df = obter_dados()

if df.empty:
    st.warning("Nenhuma vaga armazenada no banco.")
    st.stop()


# FILTROS

st.sidebar.header("Filtros")

# Filtro de categoria

opcoes = ["Todas"] + sorted(
    df["categoria"].unique().tolist()
)

categoria = st.sidebar.selectbox(
    "Categoria",
    opcoes
)

if categoria != "Todas":
    df = df[df["categoria"] == categoria]


# Filtro de empresa

opcoes_empresas = ["Todas"] + sorted(
    df["empresa"].unique().tolist()
)

empresa = st.sidebar.selectbox(
    "Empresa",
    opcoes_empresas
)

if empresa != "Todas":
    df = df[df["empresa"] == empresa]


# Filtro de pesquisa

pesquisa = st.sidebar.text_input(
    "Pesquisar cargo ou empresa"
)

if pesquisa:
    df = df[
        df["titulo"].str.contains(
            pesquisa,
            case=False,
            na=False,
            regex=False
        )
        |
        df["empresa"].str.contains(
            pesquisa,
            case=False,
            na=False,
            regex=False
        )
    ]


# INDICADORES

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total de vagas", len(df))
col2.metric("Empresas", total_empresas(df))
col3.metric("Categorias", df["categoria"].nunique())
col4.metric("Localizações", df["localizacao"].nunique())

if df.empty:
    st.warning("Nenhuma vaga corresponde aos filtros.")
    st.stop()

st.divider()


# GRÁFICOS

col1, col2 = st.columns(2)

with col1:
    categorias = vagas_por_categoria(df)

    fig = px.bar(
        x=categorias.index,
        y=categorias.values,
        labels={
            "x": "Categoria",
            "y": "Vagas"
        },
        title="Vagas por categoria"
    )

    st.plotly_chart(fig)

with col2:
    empresas = ranking_empresas(df, 10)

    fig = px.bar(
        x=empresas.values,
        y=empresas.index,
        orientation="h",
        labels={
            "x": "Vagas",
            "y": "Empresa"
        },
        title="Empresas com mais vagas"
    )

    fig.update_yaxes(autorange="reversed")

    st.plotly_chart(fig)


# TECNOLOGIAS

tecnologias = [
    "Python",
    "JavaScript",
    "Java",
    "Kotlin",
    "React",
    "SQL",
    "Docker",
    "AWS",
    "Git",
    "TypeScript",
    "Node.js",
    "PostgreSQL"
]

ranking = ranking_tecnologias(df, tecnologias)

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        x=ranking.values,
        y=ranking.index,
        orientation="h",
        labels={
            "x": "Vagas com menções",
            "y": "Tecnologia"
        },
        title="Tecnologias mais mencionadas"
    )

    fig.update_yaxes(autorange="reversed")

    st.plotly_chart(fig)

with col2:
    localizacoes = vagas_por_localizacao(df).head(10)

    fig = px.bar(
        x=localizacoes.values,
        y=localizacoes.index,
        orientation="h",
        labels={
            "x": "Vagas",
            "y": "Localização"
        },
        title="Principais localizações"
    )

    fig.update_yaxes(autorange="reversed")

    st.plotly_chart(fig)

# VAGAS POR DIA

dias = vagas_por_dia(df)

fig = px.line(
    x=dias.index,
    y=dias.values,
    markers=True,
    labels={
        "x": "Data de publicação",
        "y": "Quantidade de vagas"
    },
    title="Vagas por dia de publicação"
)

st.plotly_chart(fig)


# TABELA DE VAGAS

st.divider()

st.subheader("Explorar vagas")

st.dataframe(
    df[[
        "titulo",
        "empresa",
        "categoria",
        "localizacao",
        "data_publicacao",
        "url"
    ]],
    hide_index=True,
    column_config={
        "url": st.column_config.LinkColumn(
            "Link da vaga",
            display_text="Acessar vaga"
        )
    }
)

# ANÁLISE COM INTELIGÊNCIA ARTIFICIAL

st.divider()

st.header("Análise inteligente de vagas")

st.write(
    "Selecione uma vaga para identificar "
    "suas principais habilidades e requisitos."
)

st.caption(
    "A descrição da vaga será enviada à API do Google Gemini."
)

vaga_id = st.selectbox(
    "Selecione uma vaga",
    options=df["id"].tolist(),
    format_func=lambda id: (
        df.loc[df["id"] == id, "titulo"].iloc[0]
        + " — "
        + df.loc[df["id"] == id, "empresa"].iloc[0]
    )
)

vaga = df.loc[df["id"] == vaga_id].iloc[0]

if st.button("Analisar com IA"):

    with st.spinner("Analisando a vaga..."):

        try:
            resultado = analisar_vaga(
                vaga["titulo"],
                vaga["descricao"]
            )

            st.markdown(resultado)

        except Exception as erro:
            st.error(f"Erro ao analisar a vaga: {erro}")

st.caption(
    "A análise é gerada por IA e pode conter erros. "
    "Consulte sempre a publicação original."
)