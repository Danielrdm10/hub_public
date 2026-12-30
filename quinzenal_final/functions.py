from matplotlib import patches
import matplotlib.pyplot as plt
import seaborn as sns

from matplotlib.font_manager import FontProperties
import pandas as pd
import psycopg2

from var import DB_HOST, DB_NAME_BASES, DB_PASS, DB_USER, lvdeli, htmlimg

sns.set_theme()


def conecta_db() -> psycopg2.connect:
    con = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME_BASES,
        user=DB_USER,
        password=DB_PASS,
    )
    return con


def consultar_db(sql) -> pd.DataFrame:
    con = conecta_db()
    cur = con.cursor()
    cur.execute(sql)
    recset = cur.fetchall()
    registros = []
    for rec in recset:
        registros.append(rec)
    df = pd.DataFrame(registros)
    colnames = [desc[0] for desc in cur.description]
    df.columns = colnames
    con.close()
    return df


def cor_iec(row) -> list:
    if row.name in [
        "Letalidade violenta",
        "Roubo de rua",
        "Roubo de veículo",
        "Roubo de carga",
    ]:
        return ["background-color: #AAB29D; font-weight: bold"] * len(row)
    else:
        return [""] * len(row)


def ponto(x) -> str:
    return "{:,}".format(x).replace(",", ".")


def percent(valor) -> str:
    return f"{valor:.1f}%".replace(".", ",")


def avaliar(value) -> str:
    if value > 0:
        color = "#CC3300"
    elif value == 0:
        color = "#CCCCCC"
    else:
        color = "#308b9b"
    return "color: %s" % color


def avaliar_meta(value) -> str:
    if value > 50:
        color = "#CC3300"
    else:
        color = "#308b9b"
    return "color: %s" % color


def negrito(x) -> str:
    return "font-weight: bold"


def style(bd, nome) -> None:

    bd = (
        bd.style.set_table_styles(
            [
                {
                    "selector": "th",
                    "props": "border-left: 1px solid #FFFFFF; font-size : 21px ; text-align : left ; background-color: #1F497D; color: white ; font-family : Bahnschrift",
                },
                {"selector": "th.col_heading", "props": "text-align: center;"},
                {
                    "selector": "td",
                    "props": "text-align : center ; font-family : Bahnschrift ; border-left : 1px solid #1F497D",
                },
                {"selector": "tr:nth-of-type(odd)", "props": "background : #DCDCDC"},
                {"selector": "tr:nth-of-type(even)", "props": "background : #EEEEEE"},
            ]
        )
        .applymap(avaliar, subset=["Variação", "%"])
        .applymap(negrito, subset=["Variação", "%"])
        .set_properties(**{"font-size": "24px"})
        .set_properties(
            **{"font-weight": "bold"},
            subset=pd.IndexSlice[
                [
                    "Letalidade violenta",
                    "Roubo de veículo",
                    "Roubo de rua",
                    "Roubo de carga",
                ],
                :,
            ],
        )
        .set_properties(**{"font-size": "15px"}, subset=pd.IndexSlice[lvdeli, :])
        .set_properties(
            subset=[bd.columns[0], bd.columns[1]],
            **{"width": "117px", "color": "black"},
        )
        .set_properties(subset=["Variação", "%"], **{"width": "100px"})
        .format(
            {
                "%": percent,
                "Variação": ponto,
                bd.columns[0]: ponto,
                bd.columns[1]: ponto,
            }
        )
        .apply(cor_iec, axis=1)
    )
    html = bd.to_html()
    htmlimg.screenshot(html_str=html, save_as=f"{nome}.png", size=(1000, 565))


def style_anos(bd, nome) -> None:

    def apply_style(row) -> list:
        styles = []
        for i in range(len(row)):
            if i == 0:
                styles.append("")
            else:
                if row.iloc[i] > row.iloc[i - 1]:
                    styles.append("color: #CC3300")
                elif row.iloc[i] < row.iloc[i - 1]:
                    styles.append("color: #308b9b")
                else:
                    styles.append("")
        return styles

    bd = (
        bd.style.set_table_styles(
            [
                {
                    "selector": "th",
                    "props": "border-left: 1px solid #FFFFFF; font-size : 21px ; text-align : left ; background-color: #1F497D; color: white ; font-family : Bahnschrift",
                },
                {"selector": "th.col_heading", "props": "text-align: center;"},
                {
                    "selector": "td",
                    "props": "text-align : center ; font-family : Bahnschrift ; border-left : 1px solid #1F497D",
                },
                {"selector": "tr:nth-of-type(odd)", "props": "background : #DCDCDC"},
                {"selector": "tr:nth-of-type(even)", "props": "background : #EEEEEE"},
            ]
        )
        .set_properties(**{"font-size": "24px"})
        .set_properties(
            **{"font-weight": "bold"},
            subset=pd.IndexSlice[
                [
                    "Letalidade violenta",
                    "Roubo de veículo",
                    "Roubo de rua",
                    "Roubo de carga",
                ],
                :,
            ],
        )
        .set_properties(**{"font-size": "15px"}, subset=pd.IndexSlice[lvdeli, :])
        .set_properties(**{"width": "117px", "color": "black"})
        .format(ponto)
        .apply(cor_iec, axis=1)
        .apply(apply_style, axis=1)
    )

    html = bd.to_html()
    htmlimg.screenshot(html_str=html, save_as=f"{nome}.png", size=(1000, 565))


def estilo_metas(bd, nome, tam, quin) -> None:
    bd = (
        bd.style.set_table_styles(
            [
                {
                    "selector": "th",
                    "props": "border-left: 1px solid #FFFFFF; font-size : 21px; font-family : Bahnschrift; text-align : left; background-color: #1F497D; color: white",
                },
                {"selector": "th.col_heading", "props": "text-align: center"},
                {
                    "selector": "td",
                    "props": "border-left : 1px solid #1F497D; text-align : center",
                },
                {"selector": "tr:nth-of-type(odd)", "props": "background : #DCDCDC"},
                {"selector": "tr:nth-of-type(even)", "props": "background : #EEEEEE"},
            ]
        )
        .set_properties(**{"font-family": "Bahnschrift"})
        .set_properties(**{"font-size": "24px"})
        .set_properties(subset=bd.columns, **{"width": "140px"})
    )
    match quin:
        case 2:
            bd = bd.format(
                {
                    bd.columns[0]: ponto,
                    bd.columns[1]: ponto,
                    bd.columns[2]: ponto,
                    bd.columns[3]: ponto,
                    bd.columns[4]: ponto,
                }
            ).applymap(avaliar, subset="Variação/Meta")

        case 1:
            bd = (
                bd.format(
                    {
                        bd.columns[0]: ponto,
                        bd.columns[1]: ponto,
                    }
                )
                .format(
                    {"% da meta": percent, bd.columns[0]: ponto, bd.columns[1]: ponto}
                )
                .applymap(avaliar_meta, subset=["% da meta"])
            )

    html = bd.to_html()
    htmlimg.screenshot(html_str=html, save_as=f"{nome}.png", size=(tam, 300))


def graf_meta(quin, tabela, nome) -> None:
    plt.figure()
    meta_ = pd.Series(tabela["Meta do mês"])  ###
    match quin:
        case 2:
            rea = pd.Series(tabela["Realizado<br>Mês"])
        case 1:
            rea = pd.Series(tabela["Realizado<br>1° quinzena"])

    ref = max(rea[0], meta_[0])

    ax = rea.plot.bar(
        figsize=(7, 4.5),
        color="#4682B4",
        width=0.7,
        legend=False,
        ylim=(0, ref + ref * 0.3),
    )
    plt.axhline(meta_[0], 0.1, 0.92, color="r", **{"ls": "--"})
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

    if rea[0] > meta_[0]:
        tam = rea[0] - meta_[0]
        square = patches.Rectangle((-0.35, meta_[0]), 0.7, tam, facecolor="#FF6600")
        plt.gca().add_patch(square)
    plt.yticks([])
    plt.savefig(f"imagens/metas_{nome}.png", format="png")
    plt.close()
