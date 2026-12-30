from matplotlib.font_manager import FontProperties
import matplotlib.pyplot as plt
import pandas as pd

from var import meses


def piores(df, deli, nome, mes, ano, mesa, anoa, quin) -> None:
    pior = (
        df[
            (df["mes"] == mes)
            & (df["ano"] == ano)
            & (df["delito_do"].isin(deli))
            & (df["quin"] == quin)
        ]
        .pivot_table(index="aisp", columns="mes", aggfunc="size")
        .fillna(0)
        .astype(int)
    )

    pior_ma = (
        df[
            (df["mes"] == mesa)
            & (df["ano"] == anoa)
            & (df["delito_do"].isin(deli))
            & (df["quin"] == quin)
        ]
        .pivot_table(index="aisp", columns="mes", aggfunc="size")
        .fillna(0)
        .astype(int)
    )

    pior = pd.concat([pior_ma, pior], axis=1)

    pior.rename(columns=meses, inplace=True)
    pior = pior.fillna(0).astype(int)
    pior["dif"] = pior[pior.columns[1]] - pior[pior.columns[0]]
    pior.sort_values("dif", inplace=True)
    pior = pior[pior["dif"] > 0]
    pior = pior.tail(10)
    pior.index = pior.index.astype(str) + "ª"
    # grafico
    col0 = pior.columns[0]
    col1 = pior.columns[1]
    pior[[col0, col1]].plot.barh(
        figsize=(10, 6), color={col0: "#CC3300", col1: "darkred"}, width=0.65
    )
    for i, v in enumerate(pior[col0]):
        plt.annotate(
            str((f"{v:,}").replace(",", ".")),
            xy=(v, i - (i * 0.01) if pior.shape[0] >= 5 else i - (i * 0.05)),
            xytext=(0, 0),
            textcoords="offset points",
            va="top",
            color="#CC3300",
            fontproperties=FontProperties(
                family="Bahnschrift",
                style="normal",
                size=13 if pior.shape[0] >= 5 else 20,
                weight="bold",
            ),
        )
    for i, v in enumerate(pior[col1]):
        plt.annotate(
            str((f"{v:,}").replace(",", ".")),
            xy=(v, i if pior.shape[0] >= 5 else i + (i * 0.05)),
            xytext=(0, 5),
            textcoords="offset points",
            va="center",
            color="darkred",
            fontproperties=FontProperties(
                family="Bahnschrift",
                style="normal",
                size=13 if pior.shape[0] >= 5 else 20,
                weight="bold",
            ),
        )
    plt.yticks(fontsize=17, family="Bahnschrift", color="#1F497D")
    plt.xticks([])
    plt.ylabel("AISP", fontsize=20, family="Bahnschrift")
    plt.legend(loc="lower right")
    plt.savefig(f"imagens/{nome}.png", format="png")
    plt.close()
