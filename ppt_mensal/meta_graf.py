from matplotlib import patches
from matplotlib.font_manager import FontProperties
import pandas as pd

import matplotlib.pyplot as plt
import seaborn as sns

sns.set()


def tab_meta(meta, ano, ind_est, m):
    meta.index = meta.index.map(
        {
            "LV": "LETALIDADE VIOLENTA",
            "RR": "ROUBO DE RUA",
            "RC": "ROUBO DE CARGA",
            "RV": "ROUBO DE VEÍCULO",
        }
    )
    result = pd.merge(
        meta[m],
        ind_est[f"{m[:3]}/{ano}"],
        left_index=True,
        right_index=True,
        how="left",
    )
    result.rename(columns={m: "Meta", result.columns[1]: "Realizado"}, inplace=True)
    result.index.name = None
    result["Variação"] = result["Realizado"] - result["Meta"]
    realizado = result["Realizado"].to_frame()
    return realizado, result


def meta_graf(deli, realizado, result):
    plt.figure()
    meta = result["Meta"].loc[deli]
    rea = realizado.loc[deli]
    if rea.iloc[0] > meta:
        ref = rea.iloc[0]
    else:
        ref = meta
    ax = rea.plot.bar(
        figsize=(7, 4.5),
        color="#4682B4",
        width=0.7,
        legend=False,
        ylim=(0, ref + ref * 0.3),
    )
    plt.axhline(meta, 0.1, 0.92, color="r", **{"ls": "--"})
    for i in ax.patches:
        ax.annotate(
            (f"{round(i.get_height()):,}").replace(",", "."),
            (i.get_x() + i.get_width() / 2, i.get_height()),
            ha="center",
            va="baseline",
            fontsize=20,
            color="white",
            xytext=(0, -20),
            textcoords="offset points",
            fontproperties=FontProperties(family="Bahnschrift"),
        )
    plt.gca().set_xticklabels([])

    if rea.iloc[0] > meta:
        tam = rea.iloc[0] - meta
        square = patches.Rectangle((-0.35, meta), 0.7, tam, facecolor="#FF6600")
        plt.gca().add_patch(square)

    plt.savefig(f"./ppt_mensal/imagens_ppt/{deli}_meta.png", format="png")
    plt.close()
