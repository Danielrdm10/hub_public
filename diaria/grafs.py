import pandas as pd
from const import IEC, meses, ano, mes
import matplotlib.pyplot as plt
import seaborn as sns

sns.set()


def grafs(DEL: str, base: pd.DataFrame, armas: bool):
    if not armas:
        base = base[base["delito_do"].isin(IEC[DEL])]
    if armas:
        if DEL == "fuzil":
            base = base[base["especie"] == "fuzil"]
    base = base.groupby(["ano", "mes"]).size().reset_index()
    base["mes"] = base["mes"].map(meses).str[:3]
    atual = base[base["ano"] == ano]
    if atual[atual["mes"] == meses[mes][:3]].empty:
        atual.loc[len(atual)] = (ano, meses[mes][:3], 0)

    ano_anterior = base[base["ano"] == ano - 1]

    plt.figure(figsize=(10, 5))
    plt.plot(
        ano_anterior["mes"],
        ano_anterior[0],
        marker="o",
        markersize=5,
        c="gray",
        linestyle="--",
        alpha=0.5,
    )
    plt.plot(atual["mes"], atual[0], marker="o", markersize=5)
    plt.xticks(rotation=90, fontfamily="Bahnschrift")
    plt.yticks([])
    for xi, yi in zip(ano_anterior["mes"], ano_anterior[0]):
        plt.text(
            xi,
            yi,
            (f"{yi:,}").replace(",", "."),
            size=10,
            ha="center",
            c="grey",
            va="bottom",
            family="Bahnschrift",
        )
    for xi, yi in zip(atual["mes"][:-1], atual[0][:-1]):
        plt.text(
            xi,
            yi,
            (f"{yi:,}").replace(",", "."),
            size=10,
            ha="center",
            c="#1F497D",
            va="bottom",
            family="Bahnschrift",
        )
    mes_atual = atual.iloc[-1][0]
    plt.text(
        meses[mes][:3],
        mes_atual + (mes_atual * 0.01),
        (f"{mes_atual:,}").replace(",", "."),
        size=12,
        ha="center",
        c="green",
        va="bottom",
        family="Bahnschrift",
    )
    plt.plot(meses[mes][:3], mes_atual, marker="o", markersize=7, color="green")
    plt.axhline(linewidth=1, linestyle="--", alpha=0.4, color="green", y=mes_atual)
    plt.legend([ano - 1, ano])
    plt.savefig(f"./imagens/{DEL}.jpg", format="jpg")
