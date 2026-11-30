
import requests


def coletar_vagas():
    url = "https://remotive.com/api/remote-jobs"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        dados = response.json()

        return dados["jobs"]

    except requests.exceptions.Timeout:
        print("A API demorou demais para responder.")

    except requests.exceptions.ConnectionError:
        print("Não foi possível conectar à API.")

    except requests.exceptions.RequestException as erro:
        print(f"Erro na requisição: {erro}")

    except (KeyError, ValueError):
        print("A API retornou dados inválidos.")

    return None


def filtrar_vagas(vagas, categoria):
    vagas_filtradas = []

    for vaga in vagas:
        if vaga.get("category", "").lower() == categoria.strip().lower():
            vagas_filtradas.append(vaga)

    return vagas_filtradas


def exibir_vagas(vagas, limite=5):
    for vaga in vagas[:limite]:
        print(f"Cargo: {vaga['title']}")
        print(f"Empresa: {vaga['company_name']}")
        print(f"Categoria: {vaga['category']}")
        print(f"ID: {vaga['id']}")
        print(f"URL: {vaga['url']}")
        print("-" * 40)

def contar_vagas(vagas):
    return len(vagas)


if __name__ == "__main__":
    vagas = coletar_vagas()

    if vagas is not None:
        print("Fonte: Remotive")
        print(f"Total de vagas: {contar_vagas(vagas)}")

        categoria_desejada = input("Digite a categoria desejada: ")

        vagas_filtradas = filtrar_vagas(vagas, categoria_desejada)

        print(f"Vagas encontradas: {contar_vagas(vagas_filtradas)}")

        if vagas_filtradas:
            exibir_vagas(vagas_filtradas, 3)
        else:
            print("Nenhuma vaga encontrada.")
