# Data Pilot — Análise Inteligente de Dados com Agentes de IA

O **Data Pilot** é uma aplicação de análise de vendas em Python que combina um painel interativo (`Streamlit` + `Plotly Express`) com um assistente em linguagem natural integrado à **OpenRouter** (`openrouter/free`). A regra central do projeto é que **o Python calcula as métricas e a IA apenas explica**, evitando números inventados.

## Origem dos Dados e Preparação

* **Base bruta:** `data/sales.csv` (500 registros de pedidos contendo `pedido_id`, `data`, `produto`, `categoria`, `cliente_id`, `cidade`, `canal`, `quantidade`, `preco_unitario` e `status`).
* **Limpeza e padronização:** Remoção de duplicados, normalização de nomes de colunas, conversão de datas para `datetime`, padronização do campo `status` (`concluido`, `cancelado`, etc.), cálculo da coluna `receita` e exportação/leitura do arquivo tratado (`sales_clean_camile.csv`) utilizando `;` como separador e `,` como separador decimal.

## Como Instalar, Configurar o `.env` e Rodar

1. Clone o repositório público:
```bash
git clone https://github.com/abcamile/data-pilot.git
cd data-pilot

```


2. Crie e ative um ambiente virtual (Python 3.11+) e instale as dependências:
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt streamlit plotly requests

```


3. Configure as variáveis de ambiente a partir do `.env.example` (o `.env` está no `.gitignore` e **não** é versionado):
```bash
cp .env.example .env

```


Edite o `.env` e preencha sua `OPENROUTER_API_KEY` (mantendo `OPENROUTER_MODEL=openrouter/free`, ou outro modelo compatível com *function calling* na OpenRouter).
4. Execute o painel com Streamlit:
```bash
streamlit run app.py

```


*(Você também pode abrir e executar o notebook `data-pilot.ipynb` no [Google Colab](https://colab.research.google.com/drive/14ourImCf2cfczP43rDqTFKj4wN8gdPBX) para acompanhar a exploração, limpeza, métricas e gráficos.)*

## Ferramentas do Agente e Melhorias Implementadas

* **Cálculo de métricas sobre pedidos concluídos (`calcular_metricas_gerais` / `receita_media_por_cliente`):** Calcula receita total, pedidos concluídos, ticket médio, clientes únicos, receita média por cliente e taxa de cancelamento, com suporte a filtro por categoria.
* **Consulta de ranking de cidades (`obter_top_cidades`):** Identifica as cidades com maior receita em pedidos concluídos.
* **Melhorias escolhidas ("Ideias para Evoluir"):**
* **Receita média por cliente (`receita_media_por_cliente`):** Métrica que divide a receita total dos pedidos concluídos pelo número de clientes únicos (`R$ 6.951,24` no recorte geral de `295` pedidos concluídos e `94` clientes únicos).
* **Top 5 cidades que mais vendem:** Ranking e gráfico de barras em Plotly Express com as 5 cidades de maior receita em pedidos concluídos (liderado por Porto Alegre, Salvador, Brasília, Rio de Janeiro e Fortaleza).



## Evidências de Funcionamento (Painel e Chat)

### Painel de Vendas

<img width="1918" height="997" alt="image" src="https://github.com/user-attachments/assets/2a97c614-aaf2-46bc-84fb-c3a896bb19d1" />

<img width="1915" height="1003" alt="image" src="https://github.com/user-attachments/assets/59ac6b69-525b-4b07-833f-2f7acc5df76f" />

<img width="1918" height="984" alt="image" src="https://github.com/user-attachments/assets/8d1eca20-55fe-46d8-a866-759f69c15d8c" />




### Chat com IA

<img width="1918" height="1003" alt="image" src="https://github.com/user-attachments/assets/c3a9ddd4-b681-4b60-983e-47bbefdf1d4e" />

<img width="1918" height="990" alt="image" src="https://github.com/user-attachments/assets/eebdef88-df3c-4383-a690-3839583c86dc" />

