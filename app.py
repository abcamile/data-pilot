import json
import os
import pandas as pd
import plotly.express as px
import requests
import streamlit as st

st.set_page_config(page_title="Data Pilot", layout="wide")
st.title("Data Pilot — Análise Inteligente de Vendas")

CSV_PATH = "data_processed/sales_clean_camile.csv"
df = pd.read_csv(CSV_PATH, sep=";", decimal=",")
df["data"] = pd.to_datetime(df["data"], errors="coerce")

categorias = ["Todas"] + sorted(df["categoria"].dropna().unique().tolist())
cat_selecionada = st.sidebar.selectbox("Filtrar por categoria", categorias)

df_filtrado = df if cat_selecionada == "Todas" else df[df["categoria"] == cat_selecionada]
concluidos = df_filtrado[df_filtrado["status"] == "concluido"]

receita_total = float(concluidos["receita"].sum())
qtd_pedidos = int(len(concluidos))
ticket_medio = float(receita_total / qtd_pedidos) if qtd_pedidos > 0 else 0.0
clientes_unicos = int(concluidos["cliente_id"].nunique())
receita_cliente = float(receita_total / clientes_unicos) if clientes_unicos > 0 else 0.0

aba_painel, aba_chat = st.tabs(["Painel de Vendas", "Chat com IA (Data Pilot)"])

with aba_painel:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Receita Total", f"R$ {receita_total:,.2f}")
    c2.metric("Pedidos Concluídos", f"{qtd_pedidos}")
    c3.metric("Ticket Médio", f"R$ {ticket_medio:,.2f}")
    c4.metric("Receita Média / Cliente", f"R$ {receita_cliente:,.2f}")

    concluidos_mes = concluidos.copy()
    concluidos_mes["mes"] = concluidos_mes["data"].dt.to_period("M").astype(str)
    receita_mes = concluidos_mes.groupby("mes", as_index=False)["receita"].sum().sort_values("mes")

    fig_mes = px.line(
        receita_mes,
        x="mes",
        y="receita",
        markers=True,
        title="Receita Mensal (Pedidos Concluídos)",
        labels={"mes": "Mês", "receita": "Receita (R$)"},
    )
    st.plotly_chart(fig_mes, use_container_width=True)

    top_cidades = (
        concluidos.groupby("cidade", as_index=False)["receita"]
        .sum()
        .sort_values("receita", ascending=False)
        .head(5)
    )
    fig_cid = px.bar(
        top_cidades,
        x="cidade",
        y="receita",
        title="Top 5 Cidades por Receita",
        labels={"cidade": "Cidade", "receita": "Receita (R$)"},
    )
    st.plotly_chart(fig_cid, use_container_width=True)

with aba_chat:
    pergunta = st.text_input("Faça uma pergunta sobre as vendas (ex.: receita média por cliente ou top 5 cidades):")
    if st.button("Perguntar") and pergunta:
        api_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
        model = os.environ.get("OPENROUTER_MODEL", "openrouter/free").strip()
        resumo = {
            "categoria": cat_selecionada,
            "receita_total": round(receita_total, 2),
            "pedidos_concluidos": qtd_pedidos,
            "ticket_medio": round(ticket_medio, 2),
            "clientes_unicos": clientes_unicos,
            "receita_media_por_cliente": round(receita_cliente, 2),
            "top_5_cidades": top_cidades.to_dict(orient="records"),
        }
        if not api_key:
            st.info("Sem OPENROUTER_API_KEY configurada; resposta calculada diretamente em Python:")
            st.json(resumo)
        else:
            headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
            payload = {
                "model": model,
                "messages": [
                    {
                        "role": "system",
                        "content": "Responda em português usando estritamente os números fornecidos no contexto.",
                    },
                    {
                        "role": "user",
                        "content": f"Dados calculados em Python: {json.dumps(resumo, ensure_ascii=False)}\n\nPergunta: {pergunta}",
                    },
                ],
            }
            r = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=payload, timeout=60)
            r.raise_for_status()
            st.write(r.json()["choices"][0]["message"]["content"])
