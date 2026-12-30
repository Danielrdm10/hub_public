import pandas as pd

from .defs_aux import avaliar, ponto, percent
from .const import lvdeli


def estilo_padrao(x):
    df = (
        x.style.set_table_styles(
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
    )

    return df


def cor_iec(row):
    if row.name in [
        "LETALIDADE VIOLENTA",
        "ROUBO DE RUA",
        "ROUBO DE VEÍCULO",
        "ROUBO DE CARGA",
    ]:
        return ["background-color: #AAB29D; font-weight: bold"] * len(row)
    else:
        return [""] * len(row)


def estilo_indicadores(x):
    x = estilo_padrao(x)
    x.applymap(avaliar, subset=["Variação", "%"]).set_properties(
        **{"font-weight": "bold"},
        subset=pd.IndexSlice[
            [
                "LETALIDADE VIOLENTA",
                "ROUBO DE VEÍCULO",
                "ROUBO DE RUA",
                "ROUBO DE CARGA",
            ],
            :,
        ],
    ).set_properties(
        **{"font-size": "18px"}, subset=pd.IndexSlice[lvdeli, :]
    ).set_properties(
        subset=[x.columns[0], x.columns[1], "Variação", "%"], **{"width": "150px"}
    ).format(
        {"%": percent, "Variação": ponto, x.columns[0]: ponto, x.columns[1]: ponto}
    ).apply(cor_iec, axis=1)
    return x


def estilo_metas(x):
    x = estilo_padrao(x)
    x.applymap(avaliar, subset=["Variação"]).set_properties(
        subset=[x.columns[0], x.columns[1], "Variação"], **{"width": "140px"}
    ).format({"Variação": ponto, x.columns[0]: ponto, x.columns[1]: ponto})
    return x


def estilo_produc(x):

    def ava_prod(value):
        if value > 0:
            color = "#308b9b"
        elif value == 0:
            color = "#CCCCCC"
        else:
            color = "#FF6600"
        return "color: %s" % color

    x = estilo_padrao(x)
    x.applymap(ava_prod, subset=["Variação", "%"]).set_properties(
        subset=[x.columns[0], x.columns[1], "Variação", "%"], **{"width": "150px"}
    ).format(
        {"%": percent, "Variação": ponto, x.columns[0]: ponto, x.columns[1]: ponto}
    )
    return x
