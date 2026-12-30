import pandas as pd
import seaborn as sns
import psycopg2
from dotenv import load_dotenv
import os

from .const import leg, ordem, estr, meses, m, lvdeli, rbdeli, htmlimg

load_dotenv()
sns.set()

HOST = os.getenv("DB_HOST")
DATABASE = os.getenv("DB_NAME_BASES")
USER = os.getenv("DB_USER")
PASSWORD = os.getenv("DB_PASS")


def conecta_db():
    con = psycopg2.connect(
        host=HOST,
        database=DATABASE,
        user=USER,
        password=PASSWORD,
    )
    return con


# Função para consultas no banco
def consultar_db(sql):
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


def formatar(valor):
    return "{:,.2f}".format(valor)


def tabelar(x):
    x["Variação"] = x[x.columns[0]] - x[x.columns[1]]
    x.index.name = None
    x["%"] = 0

    for i in range(0, x.shape[0]):
        x.iloc[i, 3] = round(((x.iloc[i, 0] - x.iloc[i, 1]) / x.iloc[i, 1]) * 100, 2)
        if (x.iloc[i, 1] < 50) | (x.iloc[i, 0] < 50):
            x.iloc[i, 3] = 0

    for i in range(0, x.shape[0]):
        x.iloc[i, 3] = formatar(x.iloc[i, 3])
    x["%"] = x["%"].astype(float)


def est(mes, m, ano, tipo, df):

    # Filtrando e agrupando dados
    filtro = (df["mes"] <= mes) if tipo != 1 else (df["mes"] == mes)
    IND_EST = df[filtro & (df["ano"] == ano)][["delito_do", "ano", "mes"]].astype(int)
    # Agrupando por delito_do
    x = IND_EST.groupby("delito_do").size().reset_index()
    if not (x["delito_do"] == 76).any():
        nova = pd.DataFrame([{"delito_do": 76, 0: 0}])
        x = pd.concat([x, nova], ignore_index=True)

    # Convertendo para int
    x[0] = x[0].astype(int)
    # Agrupando LV e RR
    RR = x[x["delito_do"].isin([15, 16, 19])].sum(numeric_only=True).to_frame().T
    LV = x[x["delito_do"].isin([1, 2, 3, 34, 76])].sum(numeric_only=True).to_frame().T
    # Adicionando LV e RR ao dataframe
    x = pd.concat([x, RR, LV], ignore_index=True)
    # Renomeando os índices de delito_do
    x["delito_do"] = x["delito_do"].replace(leg)
    # Ajustando o índice
    x.set_index("delito_do", inplace=True)
    # Reordenando linhas
    x = x.reindex(ordem)
    if tipo == 1:
        x.rename(columns={0: f"{m[:3]}/{ano}"}, inplace=True)
    else:
        x.rename(columns={0: f"Jan a {m[:3]}/{ano}"}, inplace=True)
    return x


def inc_ant(ano, df):
    x = df[(df["delito_do"].isin(estr)) & (df["ano"] == ano)]
    x = (
        pd.DataFrame(x.groupby("delito_do").size())
        .reset_index()
        .rename(columns={0: f"{ano}"})
    )
    if not (x["delito_do"] == 74).any():
        nova = pd.DataFrame([{"delito_do": 76, str(ano): 0}])
        x = pd.concat([x, nova], ignore_index=True)
    RR = x[x["delito_do"].isin([15, 16, 19])].astype(int)
    LV = x[x["delito_do"].isin([1, 2, 3, 34, 76])].astype(int)
    # add LV e RR
    x = pd.concat([x, pd.DataFrame(RR.sum()).T])
    x = pd.concat([x, pd.DataFrame(LV.sum()).T])
    x["delito_do"] = x["delito_do"].replace(leg)
    x.set_index("delito_do", inplace=True)
    return x


def obs(num, tab, deli, j, tipo):

    for i in j.itertuples():
        if tab.loc[deli, tab.columns[0]] > j.iloc[0, num - 1]:
            return "-"
        elif tab.loc[deli, tab.columns[0]] >= i[num]:
            if tipo == 1:
                return f"Menor mês desde {meses[i[2]]} de {i[1]}"
            elif tipo == 2:
                return f"Menor {m} desde {i[1]}"
            elif tipo == 3:
                return f"Menor acumulado desde {i[1]}"
    if tipo == 1:
        return "Menor mês da série (1991)"
    if tipo == 2:
        return f"Menor {m} da série (1991)"
    if tipo == 3:
        return "Menor acumulado da série (1991)"


def tab_img(tab, nome, x, y, tipo, invert, obs, risp):
    db = style(tab)
    if tipo == 1:
        db.set_properties(
            **{"font-weight": "bold"},
            subset=pd.IndexSlice[
                [
                    "Letalidade Violenta",
                    "Roubo de Veículo",
                    "Roubo de Rua",
                    "Roubo de Carga",
                ],
                :,
            ],
        ).set_properties(**{"font-size": "18px"}, subset=pd.IndexSlice[lvdeli, :])
    if invert == 1:
        db.applymap(avaliar2, subset=["Variação", "%"])
    if obs == 1:
        if "Obs" in tab.columns:
            db.set_properties(
                subset=["Obs"], **{"width": "300px"}, **{"font-size": "17px"}
            )
    else:
        db.set_properties(**{"font-size": "18px"}, subset=pd.IndexSlice[rbdeli, :])
    if risp == 1:
        db.apply(cor_rbft, axis=1)
    html = db.to_html()
    htmlimg.screenshot(html_str=html, save_as=f"{nome}.png", size=(x, y))


# style da tabela
def avaliar(value):
    if value > 0:
        color = "#FF6600"
    elif value == 0:
        color = "#CCCCCC"
    else:
        color = "#308b9b"
    return "color: %s" % color


def avaliar2(value):
    if value > 0:
        color = "#308b9b"
    elif value == 0:
        color = "#CCCCCC"
    else:
        color = "#FF6600"
    return "color: %s" % color


def negrito(x):
    return "font-weight: bold"


def ponto(x):
    return "{:,}".format(x).replace(",", ".")


def virg(x):
    return "{}".format(x).replace(".", ",")


def percent(valor):
    return f"{valor:.1f}%".replace(".", ",")


def percent_(valor):
    return f"{valor:.0f}%".replace(".", ",")


def cor_rbft(row):
    if row.name in ["Total de Roubos", "Total de Furtos"]:
        return ["background-color: #AAB29D; font-weight: bold"] * len(row)
    else:
        return [""] * len(row)


def style(x):
    bd = (
        x.style.set_table_styles(
            [
                {"selector": "th", "props": "border-left: 1px solid #FFFFFF"},
                {"selector": "th.col_heading", "props": "text-align: center;"},
                {"selector": "th", "props": "font-size : 21px"},
                {"selector": "th", "props": "font-family : Helvetica"},
                {"selector": "td", "props": "border-left : 1px solid #1F497D"},
                {"selector": "td", "props": "text-align : center"},
                {"selector": "th", "props": "text-align : left"},
                {"selector": "th", "props": "background-color: #1F497D; color: white"},
                {"selector": "tr:nth-of-type(odd)", "props": "background : #DCDCDC"},
                {"selector": "tr:nth-of-type(even)", "props": "background : #EEEEEE"},
            ]
        )
        .applymap(avaliar, subset=["Variação", "%"])
        .applymap(negrito, subset=["Variação", "%"])
        .set_properties(subset=[x.columns[0], x.columns[1]], **{"width": "117px"})
        .set_properties(subset=["Variação", "%"], **{"width": "100px"})
        .set_properties(**{"font-size": "24px"})
        .set_properties(**{"font-family": "Helvetica"})
        .format(
            {"%": percent, "Variação": ponto, x.columns[0]: ponto, x.columns[1]: ponto}
        )
    )
    return bd


def style_4anos(x, nome):

    def apply_style(row):
        styles = []
        for i in range(len(row)):
            if i == len(row) - 1:
                styles.append("")  # Última coluna não tem comparação
            else:
                if row[i] < row[i + 1]:
                    styles.append("color: #308b9b")
                else:
                    styles.append("color: #FF6600")
        return styles

    # def apply_style(row):
    #    styles = []
    #   for i in range(len(row)):
    #       if i == 0:
    #        if row[i] > row[i - 1]:
    #             styles.append('color: red')
    #         else:
    #             styles.append('color: green')
    # return styles

    bd = (
        x.style.set_table_styles(
            [
                {"selector": "th", "props": "border-left: 1px solid #FFFFFF"},
                {"selector": "th.col_heading", "props": "text-align: center;"},
                {"selector": "th", "props": "font-size : 21px"},
                {"selector": "th", "props": "font-family : Helvetica"},
                {"selector": "td", "props": "border-left : 1px solid #1F497D"},
                {"selector": "td", "props": "text-align : center"},
                {
                    "selector": "tr:nth-of-type(even) th:first-child",
                    "props": "background : #2f598d",
                },
                {"selector": "th", "props": "text-align : left"},
                {"selector": "th", "props": "background-color: #1F497D; color: white"},
                {"selector": "tr:nth-of-type(odd)", "props": "background : #DCDCDC"},
                {"selector": "tr:nth-of-type(even)", "props": "background : #EEEEEE"},
            ]
        )
        .set_properties(**{"width": "117px"})
        .set_properties(**{"font-size": "24px"})
        .set_properties(**{"font-family": "Helvetica"})
        .format(ponto)
        .apply(apply_style, axis=1)
    )
    html = bd.to_html()
    htmlimg.screenshot(html_str=html, save_as=f"{nome}.png", size=(1000, 460))


def mostrar_numeros(df):
    for i in df.patches:
        df.annotate(
            round(i.get_height()),
            (i.get_x() + i.get_width() / 2, i.get_height()),
            ha="center",
            va="baseline",
            fontsize=20,
            color="white",
            xytext=(0, -20),
            textcoords="offset points",
        )


def produt(mes, ano, tipo, nome, df_0, arm):
    if tipo == 1:
        x = df_0[
            (df_0["mes"] == mes)
            & (df_0["ano"] == ano)
            & (
                (df_0["apf"] == 1)
                | (
                    df_0["delito_do"].isin([30, 26, 31])
                )  # o 31 é cumprimeiro de mandado de prisão, se corrigir não precisa
                | (df_0["cmp"] == 1)
            )
        ]
        armas = arm[(arm["ano"] == ano) & (arm["mes"] == mes)]

    if tipo == 2:
        x = df_0[
            (df_0["mes"] <= mes)
            & (df_0["ano"] == ano)
            & (
                (df_0["apf"] == 1)
                | (
                    df_0["delito_do"].isin([30, 26, 31])
                )  # o 31 é cumprimeiro de mandado de prisão, se corrigir não precisa
                | (df_0["cmp"] == 1)
            )
        ]
        armas = arm[(arm["ano"] == ano) & (arm["mes"] <= mes)]

    apf = x[x["apf"] == 1].shape[0]
    cmp = x[x["cmp"] == 1].shape[0]  # calculo certo, considerando apenas o CMP 1
    # cmp = x[x['delito_do']==31].shape[0] # paleativo, considera pra cmp o delito_do 31, desconsiderando a idade
    recvei = x[x["delito_do"] == 30].shape[0]
    apredrog = x[x["delito_do"] == 26].shape[0]
    armapr = armas.shape[0]
    fuz = armas[armas["especie"] == "fuzil"].shape[0]
    x = pd.DataFrame(
        [armapr, fuz, apredrog, cmp, apf, recvei],
        [
            "Armas apreendidas",
            "Fuzis apreendidos",
            "Apreensão de drogas",
            "Mandados de prisão",
            "Prisão em flagrante",
            "Recuperação de veículo",
        ],
    )
    x.rename(columns={0: nome}, inplace=True)
    return x
