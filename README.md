# Desempenho das entregas no e-commerce brasileiro

Painel de logística para comparar pontualidade, volume e tempo por etapa nas 27 UFs. Analisa os pedidos de 2016 a 2018 da Olist.

**[Abrir painel interativo](https://codetrius.github.io/logistica-desempenho-entregas/)**

![Painel de prazos de entrega com indicadores nacionais, tempos por etapa e comparação por estado](painel.png)

## Qual estado investigar primeiro?

O Rio de Janeiro reúne volume e frequência de atrasos. Entre 12.350 pedidos entregues no estado, 1.495 atrasaram (12,1%). No país foram 6.534 atrasos em 96.470 entregas (6,8%). São Paulo teve mais atrasos em números absolutos (1.820), mas teve também 40.494 entregas e uma taxa de 4,5%.

No RJ, da compra à postagem a mediana foi de 2,21 dias, próxima à nacional de 2,20. Da postagem à entrega foram 8,36 dias no RJ e 7,10 no Brasil. Eu começaria investigando o transporte até o destino e comparando rotas de origem e destino semelhantes. Esses resultados descrevem a amostra histórica e não identificam a causa dos atrasos.

## Como os indicadores foram calculados

- A unidade de análise é o pedido. A tabela de pedidos é ligada à UF do cliente por customer_id.
- Entram pedidos com status delivered, destino conhecido e datas de entrega real e prevista preenchidas. A entrega no próprio dia prometido conta como pontual. A taxa de atraso usa todos os pedidos elegíveis do recorte.
- O atraso mediano usa apenas os pedidos atrasados e mede a diferença em dias de calendário. No Brasil foi de sete dias.
- Para comparar etapas, usamos o mesmo conjunto de pedidos com compra, entrega à transportadora e entrega ao cliente em ordem cronológica (96.281 no país). A duração usa horas transcorridas convertidas em dias. A comparação entre UFs considera todos os pedidos elegíveis, inclusive os sem sequência válida para medir etapas.

## Executar com Python

Usando Python 3.12 a partir da raiz do repositório:

~~~sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
~~~

A versão Streamlit e a versão publicada no GitHub Pages leem os mesmos indicadores agregados em docs/indicadores.json. Para reproduzi-los, baixe o ZIP original da Olist e execute:

~~~sh
python scripts/preparar.py caminho/para/brazilian-ecommerce.zip
~~~

## Dados

Fonte: [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), disponibilizado pela Olist sob [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Os indicadores são uma adaptação agregada dessas tabelas e são compartilhados sob a mesma licença. O repositório publica apenas agregados por UF e país.
