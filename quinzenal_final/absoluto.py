import matplotlib.pyplot as plt


def absoluto(df, deli, nome, mes, ano, quin):
    atual = df[(df["mes"] == mes) & (df["ano"] == ano) & (df["quin"] == quin)]

    absoluto = (
        atual[atual["delito_do"].isin(deli)]
        .groupby("aisp")
        .size()
        .sort_values(ascending=False)
        .head(10)
    )
    porcent = round(
        (absoluto / atual[atual["delito_do"].isin(deli)].shape[0]) * 100
    ).astype(int)
    absoluto.index = absoluto.index.astype(str) + "ª"
    absoluto.plot.bar(color="#CC3300")
    for i, j in zip(range(absoluto.index.shape[0]), absoluto.values):
        plt.text(
            i,
            j,
            (f"{j:,}").replace(",", "."),
            ha="center",
            family="Bahnschrift",
            c="#CC3300",
        )
    for i, j, k in zip(range(absoluto.index.shape[0]), absoluto.values, porcent):
        plt.text(
            i,
            j - (j * 0.3),
            f"{k}%",
            ha="center",
            family="Bahnschrift",
            c="white",
            fontsize=8,
        )
    plt.yticks([])
    plt.xticks(fontname="Bahnschrift", fontsize=13, c="#4d73b1", rotation=0)
    plt.xlabel("AISP", family="Bahnschrift", c="#4d73b1")
    plt.savefig(f"imagens/{nome}.png", format="png")
    plt.close()
