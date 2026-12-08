import json
from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Prazos de entrega", layout="wide")
data = json.loads((Path(__file__).parent / "docs" / "indicadores.json").read_text())
st.title("Prazos de entrega")
st.caption("Pedidos entregues pela rede da Olist · Brasil · 2016–2018")
region = st.selectbox("Destino", ["Brasil", *data["estados"]])
row = data["brasil"] if region == "Brasil" else data["estados"][region]
cols = st.columns(3)
cols[0].metric("Pedidos entregues", f"{row['total']:,}".replace(",", "."))
cols[1].metric("No prazo", f"{100 * (1 - row['atrasados'] / row['total']):.1f}%".replace(".", ",") if row['total'] else "—")
cols[2].metric("Atraso mediano entre atrasados", f"{row['atraso_mediano']:g} dias" if row['atraso_mediano'] is not None else "—")
st.subheader("Tempo mediano por etapa")
st.bar_chart(pd.Series({"Compra até postagem": row["compra_postagem"],
                        "Postagem até entrega": row["postagem_entrega"]}, name="Dias"))
st.caption(f"Calculado sobre {row['etapas_validas']} pedidos com as três datas em ordem cronológica.")
st.subheader("Comparação dos estados")
ranking = pd.DataFrame(data["estados"]).T
ranking["Atraso (%)"] = (100 * ranking.atrasados / ranking.total).round(2)
st.dataframe(ranking.rename(columns={"total": "Entregues", "atrasados": "Atrasados"})
             [["Entregues", "Atrasados", "Atraso (%)"]].sort_values("Atrasados", ascending=False))
st.caption("Fonte: Olist · Brazilian E-Commerce Public Dataset · CC BY-NC-SA 4.0")
