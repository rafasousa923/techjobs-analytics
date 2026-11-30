
import logging
import sys

from collector import coletar_vagas
from database import criar_tabela, salvar_vagas, contar_vagas


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("automation.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)


def atualizar_banco():

    logging.info("Iniciando coleta de vagas.")

    try:
        criar_tabela()

        total_anterior = contar_vagas()

        vagas = coletar_vagas()

        if vagas is None:
            logging.error("Falha na coleta de vagas.")
            return False

        salvar_vagas(vagas)

        total_atual = contar_vagas()
        novas_vagas = total_atual - total_anterior

        logging.info(f"Vagas recebidas: {len(vagas)}")
        logging.info(f"Novas vagas: {novas_vagas}")
        logging.info(f"Total no banco: {total_atual}")

        logging.info("Coleta finalizada com sucesso.")

        return True

    except Exception:
        logging.exception("Erro durante a atualização.")
        return False


if __name__ == "__main__":
    sucesso = atualizar_banco()
    sys.exit(0 if sucesso else 1)
