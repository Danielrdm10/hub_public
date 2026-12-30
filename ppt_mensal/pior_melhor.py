from matplotlib.font_manager import FontProperties
import matplotlib.pyplot as plt
import seaborn as sns
from .const import bat

sns.set()


def pior_melhor(deli, df_, ano, mes, anoa):
    pi_me = df_[(df_["ano"] >= anoa) & (df_["mes"] <= mes)]
    pi_me["aisp"] = pi_me["aisp"].astype(int)
    x = pi_me[pi_me["delito_do"].isin(deli)]
    x = x.groupby(["ano", "aisp"]).size().reset_index()
    x = x.pivot_table(index="aisp", columns="ano", aggfunc="sum", fill_value=0)
    x.index.name = None
    x.columns.name = None
    x.columns = x.columns.droplevel(level=0)

    if ano not in x.columns:  #######
        x[ano] = 0  #######

    x["dif"] = x[ano] - x[anoa]
    x.sort_values(by="dif", inplace=True)
    pior = x.tail(10)
    pior = pior[pior["dif"] > 0]
    melhor = x.head(10).sort_values(by="dif", ascending=False)
    melhor = melhor[melhor["dif"] < 0]

    melhor.index = melhor.index.map(bat)
    pior.index = pior.index.map(bat)

    return melhor, pior, deli


def graf_pi_me(func, var, ano, nome, anoa):
    x, y, deli = func
    if deli == [2]:
        return  ############################
    for k, j in zip(["melhor", "pior"], [x, y]):
        vari = var[k]
        plt.figure()
        j[[ano, anoa]].plot.barh(
            figsize=(10, 6), color={ano: vari[1], anoa: vari[2]}, width=0.65
        )
        for i, v in enumerate(j[ano]):
            plt.annotate(
                str((f"{v:,}").replace(",", ".")),
                xy=(v, i),
                xytext=(0, 0),
                textcoords="offset points",
                va="top",
                color=vari[1],
                fontproperties=FontProperties(
                    family="Bahnschrift", style="normal", size=13, weight="bold"
                ),
            )
        for i, v in enumerate(j[anoa]):
            plt.annotate(
                str((f"{v:,}").replace(",", ".")),
                xy=(v, i),
                xytext=(0, 5),
                textcoords="offset points",
                va="center",
                color=vari[2],
                fontproperties=FontProperties(
                    family="Bahnschrift", style="normal", size=13, weight="bold"
                ),
            )
        plt.yticks(fontsize=17, family="Bahnschrift", color="#1F497D")
        plt.xticks([])
        plt.ylabel("")
        plt.legend(loc="lower right")
        plt.savefig(
            f"./ppt_mensal/imagens_ppt/_{nome}_{vari[3]}.png",
            format="png",
            bbox_inches="tight",
        )
        plt.close()
