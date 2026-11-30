
import sqlite3
from collector import coletar_vagas


def conectar():
    return sqlite3.connect("jobs.db")


def criar_tabela():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vagas (
            id INTEGER PRIMARY KEY,
            titulo TEXT NOT NULL,
            empresa TEXT NOT NULL,
            categoria TEXT,
            localizacao TEXT,
            data_publicacao TEXT,
            descricao TEXT,
            url TEXT
        )
    """)

    conexao.commit()
    conexao.close()


def salvar_vagas(vagas):
    conexao = conectar()
    cursor = conexao.cursor()

    for vaga in vagas:
        cursor.execute("""
            INSERT OR IGNORE INTO vagas (
                id,
                titulo,
                empresa,
                categoria,
                localizacao,
                data_publicacao,
                descricao,
                url
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            vaga["id"],
            vaga["title"],
            vaga["company_name"],
            vaga.get("category"),
            vaga.get("candidate_required_location"),
            vaga.get("publication_date"),
            vaga.get("description"),
            vaga.get("url")
        ))

    conexao.commit()
    conexao.close()


def listar_vagas():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM vagas")

    resultado = cursor.fetchall()

    conexao.close()

    return resultado


def contar_vagas():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT COUNT(*) FROM vagas")

    total = cursor.fetchone()[0]

    conexao.close()

    return total

def listar_por_categoria(categoria):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM vagas WHERE categoria = ?", 
                   (categoria,)
                   )

    resultado = cursor.fetchall()

    conexao.close()

    return resultado

def listar_empresas():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT DISTINCT empresa FROM vagas")

    resultado = cursor.fetchall()

    conexao.close()

    return resultado

def contar_por_categoria():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT categoria, COUNT(*) AS total
        FROM vagas
        GROUP BY categoria
        ORDER BY total DESC
    """)

    resultado = cursor.fetchall()

    conexao.close()

    return resultado

if __name__ == "__main__":
    criar_tabela()

    vagas = coletar_vagas()

    if vagas is not None:
        salvar_vagas(vagas)

        print("Fonte: Remotive")
        print(f"Vagas recebidas: {len(vagas)}")
        print(f"Total no banco: {contar_vagas()}")
    else:
        print("Não foi possível coletar as vagas.")
