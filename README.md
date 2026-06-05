# Sanitização de dados da Olist (ETL em Python)

Mini-projeto do curso SCTEC de Machine Learning e Visão Computacional - Turma 2. Trata-se de um pipeline
de limpeza (ETL) para dois conjuntos de dados da Olist, feito apenas com a
biblioteca padrão do Python (sem Pandas).

## O que o projeto faz

Lê dois CSVs (produtos e pedidos), trata os problemas de qualidade, grava
versões limpas e imprime um relatório na tela. As etapas são:

- preenche categorias de produto vazias com "Sem Categoria";
- preenche dimensões físicas vazias (peso, altura, etc.) com a média da coluna;
- padroniza os nomes de categoria (minúsculas + snake_case) usando regex;
- converte as datas de aprovação para o formato dd/mm/aaaa;
- testa a hipótese de que pedidos sem data de entrega estariam sempre cancelados;
- exibe um relatório com os totais e o resultado da hipótese.

## Dados

Os arquivos .csv não estão neste repositório — o `.gitignore` ignora todo .csv.
Baixe os dois datasets e coloque na pasta `data/`:

- olist_products_dataset.csv
- olist_orders_dataset.csv

Fonte: https://github.com/fiesc-junior-prado/mine_projeto_bloco_1

## Como rodar

Requisito: Python 3.8 ou superior. Não é preciso instalar nada além do Python,
já que o projeto usa só a biblioteca padrão.

1. Baixe os dois CSVs para a pasta `data/` (ver seção acima).
2. Execute o programa.

No Windows:

```
python main.py
```

No macOS ou Linux:

```
python3 main.py
```

Para conferir se o Python está instalado, rode `python --version` (Windows) ou
`python3 --version` (macOS/Linux). Se não tiver, baixe em https://www.python.org.

## Estrutura

- `main.py` — orquestra o pipeline (lê, trata, grava e mostra o relatório)
- `funcoes.py` — as funções de leitura, limpeza, datas e relatório
- `data/` — onde ficam os CSVs de entrada (não versionados)
- `output/` — onde os CSVs limpos são gravados (criada ao rodar)

## Decisões de tratamento

Categoria vazia vira "Sem Categoria". Mantive o rótulo com maiúsculas de
propósito, para ele se destacar no relatório e não se confundir com uma
categoria real.

Dimensões vazias foram preenchidas pela média, não descartadas. Como só 2
produtos têm dimensão faltando, descartar seria exagero e ainda
removeria o product_id desses registros, que liga produtos à tabela de pedidos.
A média é sensível a valores muito altos; se houvesse muitos vazios, a mediana
seria mais segura.

Incluído o regex como uma proteção adicional. O dataset já
vem padronizado, mas se a origem mudasse, a limpeza garantiria nomes consistentes.

## Resultado da hipótese

A ideia testada era: "pedido sem data de entrega está sempre cancelado". Os
dados não confirmam isso. Dos 2965 pedidos sem data de entrega, apenas 619
(20,9%) estão cancelados. O restante está em outros status (shipped,
unavailable, invoiced, processing), ou seja, pedidos ainda em andamento. Há
ainda 8 pedidos marcados como "delivered" sem data de entrega (provável
inconsistência) e 6 cancelados que têm data. Conclusão: na maioria dos casos, a
falta de data de entrega não é causada por cancelamento.

## Reflexão sobre Machine Learning

Com o projeto, foi possível compreender a importância da limpeza dos dados para um modelo de Machine 
Learning confiável. Se as categorias estivessem escritas de várias formas, o modelo trataria cada variação como
algo diferente e teria dificuldade de aprender o padrão real. Da mesma forma, datas mal formatadas e campos vazios 
atrapalham os cálculos. Padronizar e tratar esses dados antes de treinar reduz esse ruído.

Os testes realizados nesse projeto, revelam que a forma como tratamos os dados pode, por si só, 
causar um erro. Se eu tivesse aceitado a hipótese de que "sem data de entrega = cancelado" e marcado tudo assim, 
estaria ensinando ao modelo uma relação falsa, já que a maioria desses pedidos estava só em trânsito. Por isso 
preferi fazer o tratamento antes de ter uma conclusão. 
