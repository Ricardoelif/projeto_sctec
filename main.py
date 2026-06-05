# main.py — pipeline ETL

import os
import funcoes

# Caminhos relativos a este arquivo (funciona em qualquer pasta e sistema).
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_DADOS = os.path.join(PASTA_BASE, "data")
ARQ_PRODUTOS = os.path.join(PASTA_DADOS, "olist_products_dataset.csv")
ARQ_PEDIDOS = os.path.join(PASTA_DADOS, "olist_orders_dataset.csv")


def main():
    produtos, _ = funcoes.ler_csv(ARQ_PRODUTOS)
    pedidos, _ = funcoes.ler_csv(ARQ_PEDIDOS)
    print(f"Produtos lidos: {len(produtos)} linhas")
    print(f"Pedidos lidos:  {len(pedidos)} linhas")


if __name__ == "__main__":
    main()