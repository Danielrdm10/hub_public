import pandas as pd
from const import IEC, ano, mes, dia, dias_ano
import matplotlib.pyplot as plt
import seaborn as sns

sns.set()


def grafs_diario(DEL: str, base: pd.DataFrame, armas: bool):
    base = base[base["mes"] == mes]
    base["dia"] = base["datc"].dt.day
    if not armas:
        base = base[base["delito_do"].isin(IEC[DEL])]
    if armas:
        if DEL == "fuzil":
            base = base[base["especie"] == "fuzil"]
    base = base.groupby(["ano", "dia"]).size().reset_index()

    # incluindo os 0
    base = (
        base.set_index(["ano", "dia"])
        .groupby(level=0)
        .apply(
            lambda g: g.droplevel(0).reindex(
                range(
                    1,
                    32,
                ),
                fill_value=0,
            )
        )
        .reset_index()
    )
    base = base[
        ((base["ano"] == ano) & (base["dia"] <= dia))
        | ((base["ano"] == ano - 1) & (base["dia"] <= dias_ano[mes]))
    ]

    atual = base[base["ano"] == ano]
    ano_anterior = base[base["ano"] == ano - 1]
    plt.figure(figsize=(10, 5))
    plt.plot(
        ano_anterior["dia"],
        ano_anterior[0],
        marker="o",
        markersize=5,
        c="gray",
        linestyle="--",
        alpha=0.5,
    )
    plt.plot(atual["dia"], atual[0], marker="o", markersize=5)
    plt.xticks(rotation=90, fontfamily="Bahnschrift")
    plt.yticks([])
    for xi, yi in zip(ano_anterior["dia"], ano_anterior[0]):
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
    for xi, yi in zip(atual["dia"], atual[0]):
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
    plt.xticks(ano_anterior.dia)
    plt.legend([ano - 1, ano])
    plt.savefig(f"./imagens/{DEL}_diario.jpg", format="jpg")
