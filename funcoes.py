# funcoes.py — funções do pipeline de sanitização (ETL)

import csv
import os


def ler_csv(caminho):
    """Lê um CSV e devolve (lista de registros, lista de colunas).

    Cada registro é um dicionário {coluna: valor}, graças ao DictReader.
    """
    if not os.path.exists(caminho):
        raise FileNotFoundError(
            f"Arquivo não encontrado: '{caminho}'. "
            f"Baixe os dados (veja o README) e coloque-os na pasta 'data/'."
        )

    with open(caminho, mode="r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        registros = [linha for linha in leitor]   # carrega tudo numa lista
        colunas = leitor.fieldnames

    return registros, colunas