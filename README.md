# Desempenho das entregas no e-commerce brasileiro

Painel de logística para comparar pontualidade, volume e tempo por etapa nas 27 UFs. Analisa os pedidos de 2016 a 2018 da Olist.

**[Abrir painel interativo](https://codetrius.github.io/logistica-desempenho-entregas/)**

![Painel de prazos de entrega com indicadores nacionais, tempos por etapa e comparação por estado](painel-atrasos-rj.png)

## Atrasos no Rio de Janeiro

No Rio de Janeiro, 1.495 de 12.350 pedidos chegaram depois do prazo (12,1%). No Brasil, foram 6.534 de 96.470 (6,8%). São Paulo registrou 1.820 atrasos em 40.494 entregas (4,5%).

Da compra à postagem, o tempo mediano foi de 2,21 dias no RJ e 2,20 no país. A diferença apareceu no transporte até o cliente. Da postagem à entrega, a mediana foi de 8,36 dias no RJ e 7,10 no Brasil.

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
