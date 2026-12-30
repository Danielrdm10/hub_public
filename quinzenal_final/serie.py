import matplotlib.pyplot as plt
from var import meses


def serie(df, deli, nome, ano) -> None:
    global meses

    x = df[(df["delito_do"].isin(deli))]
    ano_atual = x[x["ano"] == ano].groupby(["mes", "quin"]).size()
    ano_ant = x[x["ano"] == ano - 1].groupby(["mes", "quin"]).size()

    ano_atual = ano_atual.reset_index()
    ano_ant = ano_ant.reset_index()

    ano_atual["mes"] = ano_atual["mes"].map(meses).str[:3]
    ano_ant["mes"] = ano_ant["mes"].map(meses).str[:3]

    ano_atual["Período"] = ano_atual["mes"] + "/" + ano_atual["quin"].astype(str)
    ano_ant["Período"] = ano_ant["mes"] + "/" + ano_ant["quin"].astype(str)

    plt.figure(figsize=(15, 7))
    plt.plot(ano_atual["Período"], ano_atual[0], marker="o", markersize=5)
    plt.plot(
        ano_ant["Período"],
        ano_ant[0],
        marker="o",
        markersize=5,
        alpha=0.5,
        linestyle="--",
        c="grey",
    )
    plt.legend([ano, ano - 1])

    for xi, yi in zip(ano_atual["Período"], ano_atual[0]):
        plt.text(
            xi,
            yi + (yi * 0.01),
            (f"{yi:,}").replace(",", "."),
            size=12,
            ha="center",
            c="#1F497D",
            va="bottom",
        )
    for xi, yi in zip(ano_ant["Período"], ano_ant[0]):
        plt.text(
            xi,
            yi + (yi * 0.01),
            (f"{yi:,}").replace(",", "."),
            size=12,
            ha="center",
            c="grey",
            va="bottom",
        )

    plt.yticks([])
    plt.savefig(f"imagens/{nome}_s.png", format="png")
    plt.close()
