import matplotlib.pyplot as plt
import seaborn as sns

import warnings


from .defs_aux import variacao
from .const import ano, mes

sns.set()
warnings.filterwarnings("ignore")


def gerar_tabela(deli, df_, meses, anoa):
    df = df_[(df_["delito_do"].isin(deli)) & (df_["ano"] >= anoa)][
        ["ano", "mes", "delito_do"]
    ]
    if mes == 1:
        df = df[df["mes"] != 12]  #########
    pivot_df = df.pivot_table(index="mes", columns="ano", aggfunc="size", fill_value=0)
    pivot_df.index = pivot_df.index.map(meses)
    if mes == 1:
        if ano not in pivot_df.columns:  #######
            pivot_df[ano] = 0  #######
    pivot_df = variacao(pivot_df)
    return pivot_df


def gerar_graf_ser_temp(v, ano, i, meta, mes, anoa):
    plt.figure()
    ax2 = v[ano].plot.line(figsize=(9, 5), linewidth=3, marker="o", c="#1F497D")
    ax = v[anoa].plot.line(
        figsize=(9, 5), linewidth=3, linestyle="--", marker="o", c="#b9b6b7"
    )

    for xi, yi in zip(range(len(v)), v[ano]):
        plt.text(
            xi,
            yi + (yi * 0.01),
            (f"{yi:,}").replace(",", "."),
            size=14,
            ha="center",
            c="#1F497D",
            va="bottom",
            family="Bahnschrift",
        )
    for xi, yi in zip(range(len(v)), v[anoa]):
        plt.text(
            xi,
            yi + (yi * 0.01),
            (f"{yi:,}").replace(",", "."),
            size=14,
            ha="center",
            c="#b9b6b7",
            va="bottom",
            family="Bahnschrift",
        )
    plt.legend([f"{ano}", f"{anoa}"], fancybox=True, shadow=True, loc="upper left")
    ax.set_xticks(range(len(v.index)))
    ax.set_xticklabels(
        v.index,
        fontsize=7 if mes >= 10 else 10,
        fontfamily="Bahnschrift",
        color="#1F497D",
    )

    if i in ("RR", "LV", "RC", "RV"):
        ax3 = meta.loc[i][:mes].plot.line(
            figsize=(15, 7),
            linewidth=2,
            marker="o",
            c="orange",
            linestyle="--",
            alpha=0.5,
        )
        plt.legend(
            [f"{ano}", f"{anoa}", "Meta"], fancybox=True, shadow=True, loc="upper left"
        )
        ax.set_xticklabels(
            v.index, fontsize=10, fontfamily="Bahnschrift", color="#1F497D"
        )

    plt.xlabel("")
    plt.yticks([])
    plt.savefig(f"./ppt_mensal/imagens_ppt/{i}.jpg", format="jpg")
    plt.close()
