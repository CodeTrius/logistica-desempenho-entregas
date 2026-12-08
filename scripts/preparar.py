"""Reproduz os indicadores a partir do ZIP original da Olist."""
import argparse
import json
from pathlib import Path
from zipfile import ZipFile

import pandas as pd


def summarize(frame):
    late = frame.loc[frame["atraso"] > 0, "atraso"]
    stages = frame.dropna(subset=["compra", "postagem", "entrega"])
    stages = stages[(stages.compra <= stages.postagem) & (stages.postagem <= stages.entrega)]
    days = pd.Timedelta(days=1)
    return {
        "total": len(frame), "atrasados": len(late),
        "atraso_mediano": float(late.median()) if len(late) else None,
        "etapas_validas": len(stages),
        "compra_postagem": round(float(((stages.postagem - stages.compra) / days).median()), 2) if len(stages) else None,
        "postagem_entrega": round(float(((stages.entrega - stages.postagem) / days).median()), 2) if len(stages) else None,
    }


def build(archive):
    with ZipFile(archive) as source:
        orders = pd.read_csv(source.open("olist_orders_dataset.csv"))
        customers = pd.read_csv(source.open("olist_customers_dataset.csv"),
                                usecols=["customer_id", "customer_state"])
    orders = orders.merge(customers, on="customer_id", how="left", validate="many_to_one")
    assert orders.order_id.is_unique
    for short, original in {"compra": "purchase_timestamp", "postagem": "delivered_carrier_date",
                            "entrega": "delivered_customer_date", "prevista": "estimated_delivery_date"}.items():
        orders[short] = pd.to_datetime(orders["order_" + original])
    valid = orders[orders.order_status.eq("delivered")].dropna(subset=["entrega", "prevista", "customer_state"]).copy()
    valid["atraso"] = (valid.entrega.dt.normalize() - valid.prevista.dt.normalize()).dt.days
    return {
        "pedidos_na_base": len(orders), "brasil": summarize(valid),
        "estados": {uf: summarize(group) for uf, group in valid.groupby("customer_state")},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("zip", type=Path)
    args = parser.parse_args()
    output = Path(__file__).resolve().parents[1] / "docs" / "indicadores.json"
    output.write_text(json.dumps(build(args.zip), indent=2, allow_nan=False) + "\n", encoding="utf-8")
