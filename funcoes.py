# funcoes.py — funções do pipeline de sanitização (ETL)

import csv
import re
import os
from datetime import datetime

# Categorias ausentes
CATEGORIA_PADRAO = "Sem Categoria"

# Colunas de dimensão física cujos vazios serão preenchidos pela média.
COLUNAS_DIMENSOES = [
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm",
]

# Formato do dataset x Formato convertido
FORMATO_DATA_ENTRADA = "%Y-%m-%d %H:%M:%S"
FORMATO_DATA_SAIDA = "%d/%m/%Y"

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

def calcular_medias_dimensoes(registros, colunas=COLUNAS_DIMENSOES):
    """Calcula a média (arredondada) de cada coluna de dimensão.

    A média ignora os campos vazios: só entra no cálculo quem tem valor.
    """
    medias = {}
    for coluna in colunas:
        soma = 0.0
        quantidade = 0
        for registro in registros:
            bruto = (registro.get(coluna) or "").strip()
            if bruto != "":
                soma += float(bruto)
                quantidade += 1
        medias[coluna] = round(soma / quantidade) if quantidade > 0 else 0
    return medias

def limpar_categoria(valor):
    """Padroniza o nome de uma categoria: minúsculas + snake_case.

    Ex.: "  Casa & Jardim!! "  ->  "casa_jardim"
    """
    if valor is None:
        return ""
    texto = valor.strip().lower()
    texto = re.sub(r"[^\w\s]", "", texto)        # tira pontuação e símbolos
    texto = re.sub(r"\s+", "_", texto.strip())   # espaços viram "_"
    texto = re.sub(r"_+", "_", texto)            # "__" repetidos viram um só
    return texto

def tratar_produtos(registros):
    """Trata a tabela de produtos: nulos de categoria e de dimensões.

    - categoria vazia -> rótulo "Sem Categoria"
    - dimensão vazia  -> média daquela coluna
    """
    medias = calcular_medias_dimensoes(registros)
    estatisticas = {
        "total_linhas": len(registros),
        "categorias_preenchidas": 0,
        "dimensoes_imputadas": 0,
        "medias_utilizadas": medias,
    }

    for registro in registros:
        # categoria
        categoria = (registro.get("product_category_name") or "").strip()
        if categoria == "":
            registro["product_category_name"] = CATEGORIA_PADRAO
            estatisticas["categorias_preenchidas"] += 1
        else:
            registro["product_category_name"] = limpar_categoria(categoria)

        # dimensões físicas
        for coluna in COLUNAS_DIMENSOES:
            valor = (registro.get(coluna) or "").strip()
            if valor == "":
                registro[coluna] = medias[coluna]
                estatisticas["dimensoes_imputadas"] += 1
            else:
                registro[coluna] = float(valor)

    return registros, estatisticas

def converter_data_br(valor):
    """Converte a data com datetime.

    Devolve "" se o campo está vazio e "[DATA_INVALIDA]" se não der pra ler.
    """
    if valor is None or valor.strip() == "":
        return ""
    try:
        data = datetime.strptime(valor.strip(), FORMATO_DATA_ENTRADA)
        return data.strftime(FORMATO_DATA_SAIDA)
    except ValueError:
        return "[DATA_INVALIDA]"
    
def analisar_pedidos(registros):
    """Trata os pedidos: testa a regra de negócio e converte as datas:
    - Entrega vazia => o pedido SEMPRE está cancelado?"
    Para responder, cruzamos a data de entrega vazia com o status do pedido.

    - Converte order_approved_at para o formato BR, gravando o resultado
    numa coluna nova (order_approved_at_br) e preservando a original.
    """
    estatisticas = {
        "total_linhas": len(registros),
        "total_cancelados": 0,
        # datas de entrega vazias
        "sem_data_entrega": 0,
        "sem_entrega_e_cancelado": 0,    # vazio E cancelado (apoia)
        "sem_entrega_outro_status": 0,   # vazio, mas NÃO cancelado (refuta)
        "cancelado_com_entrega": 0,      # cancelado COM data (contraprova)
        "status_sem_entrega": {},        # contagem por status, entre os vazios
        # conversão de datas 
        "datas_convertidas": 0,
        "datas_vazias": 0,
        "datas_invalidas": 0,
    }

    for registro in registros:
        status = (registro.get("order_status") or "").strip().lower()
        entrega = (registro.get("order_delivered_customer_date") or "").strip()

        if status == "canceled":
            estatisticas["total_cancelados"] += 1

        # olha quem está sem data de entrega
        if entrega == "":
            estatisticas["sem_data_entrega"] += 1
            estatisticas["status_sem_entrega"][status] = (
                estatisticas["status_sem_entrega"].get(status, 0) + 1
            )
            if status == "canceled":
                estatisticas["sem_entrega_e_cancelado"] += 1
            else:
                estatisticas["sem_entrega_outro_status"] += 1
        elif status == "canceled":
            # tem data de entrega, mas está cancelado
            estatisticas["cancelado_com_entrega"] += 1

        # Conversão da data de aprovação (preserva a original)
        data_br = converter_data_br(registro.get("order_approved_at"))
        registro["order_approved_at_br"] = data_br
        if data_br == "":
            estatisticas["datas_vazias"] += 1
        elif data_br == "[DATA_INVALIDA]":
            estatisticas["datas_invalidas"] += 1
        else:
            estatisticas["datas_convertidas"] += 1

    return registros, estatisticas