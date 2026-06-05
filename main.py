# main.py — pipeline ETL

import os
import funcoes

PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_DADOS = os.path.join(PASTA_BASE, "data")
PASTA_SAIDA = os.path.join(PASTA_BASE, "output")

ARQ_PRODUTOS = os.path.join(PASTA_DADOS, "olist_products_dataset.csv")
ARQ_PEDIDOS = os.path.join(PASTA_DADOS, "olist_orders_dataset.csv")
SAIDA_PRODUTOS = os.path.join(PASTA_SAIDA, "olist_products_sanitizado.csv")
SAIDA_PEDIDOS = os.path.join(PASTA_SAIDA, "olist_orders_sanitizado.csv")


def main():
    # Extract 
    produtos, colunas_produtos = funcoes.ler_csv(ARQ_PRODUTOS)
    pedidos, colunas_pedidos = funcoes.ler_csv(ARQ_PEDIDOS)

    # Transform
    produtos, estatisticas_produtos = funcoes.tratar_produtos(produtos)
    pedidos, estatisticas_pedidos = funcoes.analisar_pedidos(pedidos)

    if "order_approved_at_br" not in colunas_pedidos:
        colunas_pedidos = colunas_pedidos + ["order_approved_at_br"]

    # Load 
    funcoes.salvar_csv(SAIDA_PRODUTOS, produtos, colunas_produtos)
    funcoes.salvar_csv(SAIDA_PEDIDOS, pedidos, colunas_pedidos)

    # Relatório final
    funcoes.exibir_relatorio(estatisticas_produtos, estatisticas_pedidos)


if __name__ == "__main__":
    main()