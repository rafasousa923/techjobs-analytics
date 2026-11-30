
import pandas as pd
from database import conectar


def carregar_dados():
    conexao = conectar()

    df = pd.read_sql_query("SELECT * FROM vagas", conexao)

    conexao.close()

    return df


def limpar_dados(df):
    df = df.copy()

    df["categoria"] = df["categoria"].fillna("Não informada")
    df["localizacao"] = df["localizacao"].fillna("Não informada")
    df["descricao"] = df["descricao"].fillna("")

    df["data_publicacao"] = pd.to_datetime(
        df["data_publicacao"],
        errors="coerce",
        utc=True
    )

    return df


def vagas_por_categoria(df):
    return df["categoria"].value_counts()


def contar_tecnologia(df, tecnologia):
    resultado = df["descricao"].str.contains(
        tecnologia,
        case=False,
        na=False,
        regex=False
    )

    return resultado.sum()

def ranking_empresas(df, limite=10):
    ranking = df["empresa"].value_counts().head(limite)

    return ranking

def total_empresas(df):
    return df["empresa"].nunique()

def vagas_por_localizacao(df):
    return df["localizacao"].value_counts()

def ranking_tecnologias(df, tecnologias):
    resultados = {}

    for tecnologia in tecnologias:
        resultados[tecnologia] = contar_tecnologia(df, tecnologia)

    serie = pd.Series(resultados)

    return serie.sort_values(ascending=False)


def vagas_por_dia(df):
    return (
        df["data_publicacao"]
        .dt.date
        .value_counts()
        .sort_index()
    )
        



if __name__ == "__main__":
    df = carregar_dados()
    df = limpar_dados(df)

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

    print(f"Total de vagas: {len(df)}")
    print(f"Total de empresas: {total_empresas(df)}")

    print("\nRanking de empresas:")
    print(ranking_empresas(df))

    print("\nVagas por categoria:")
    print(vagas_por_categoria(df))

    print("\nVagas por localização:")
    print(vagas_por_localizacao(df))

    print("\nRanking de tecnologias:")
    print(ranking_tecnologias(df, tecnologias))