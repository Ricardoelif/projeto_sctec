# main.py — pipeline ETL

import os
import funcoes

# Caminhos relativos a este arquivo (funciona em qualquer pasta e sistema).
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_DADOS = os.path.join(PASTA_BASE, "data")
ARQ_PRODUTOS = os.path.join(PASTA_DADOS, "olist_products_dataset.csv")
ARQ_PEDIDOS = os.path.join(PASTA_DADOS, "olist_orders_dataset.csv")


def main():
    # Extract
    produtos, _ = funcoes.ler_csv(ARQ_PRODUTOS)
    pedidos, _ = funcoes.ler_csv(ARQ_PEDIDOS)
    print(f"Produtos lidos: {len(produtos)} linhas")
    print(f"Pedidos lidos:  {len(pedidos)} linhas")

    # Transform — produtos
    produtos, estatisticas_produtos = funcoes.tratar_produtos(produtos)
    print(f"\nCategorias preenchidas: {estatisticas_produtos['categorias_preenchidas']}")
    print(f"Dimensoes imputadas:    {estatisticas_produtos['dimensoes_imputadas']}")

    # Transform — pedidos 
    pedidos, estatisticas_pedidos = funcoes.analisar_pedidos(pedidos)
    print(f"\nPedidos cancelados:   {estatisticas_pedidos['total_cancelados']}")
    print(f"Sem data de entrega:  {estatisticas_pedidos['sem_data_entrega']}")
    print(f"  1. Vazios e cancelados:     {estatisticas_pedidos['sem_entrega_e_cancelado']}")
    print(f"  2. Vazios com outro status: {estatisticas_pedidos['sem_entrega_outro_status']}")

if __name__ == "__main__":
    main()