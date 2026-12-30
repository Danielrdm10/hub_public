import pandas as pd

from .const import es_
from .functions import avaliar, negrito, percent, ponto, tabelar
from .const import mes, ano, htmlimg, m, anoa


def estato_rbft(DF):
    estado_etits = [
        108,
        158,
        960,
        851,  # carga
        107,
        307,  # roubo veiculo
        7161,  # roubo merc
        101,
        301,  # furto veiculo
    ]

    ordem_est = [
        "Roubo de Carga",
        "Roubo de Mercadoria",
        "Roubo de Veículo",
        f"{es_}Roubo de Veículo (outros)" + "&nbsp;" * 32,
        f"{es_}Roubo de Moto",
        "Furto de Veículo",
        f"{es_}Furto de Veículo (outros)",
        f"{es_}Furto de Moto",
    ]

    legenda_est = {
        "Roubo de Carga": "Roubo de Carga",
        7161: "Roubo de Mercadoria",
        "Roubo de Veículo_": "Roubo de Veículo",
        107: f"{es_}Roubo de Veículo (outros)" + "&nbsp;" * 32,
        307: f"{es_}Roubo de Moto",
        "Furto de Veículo": "Furto de Veículo",
        101: f"{es_}Furto de Veículo (outros)",
        301: f"{es_}Furto de Moto",
    }

    def sty(x, nome):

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
                    {
                        "selector": "th",
                        "props": "background-color: #1F497D; color: white",
                    },
                    {
                        "selector": "tr:nth-of-type(odd)",
                        "props": "background : #DCDCDC",
                    },
                    {
                        "selector": "tr:nth-child(4) td",
                        "props": "font-size: 18px; font-weight: normal",
                    },
                    {
                        "selector": "tr:nth-child(5) td",
                        "props": "font-size: 18px; font-weight: normal",
                    },
                    {
                        "selector": "tr:nth-child(7) td",
                        "props": "font-size: 18px; font-weight: normal",
                    },
                    {
                        "selector": "tr:nth-child(8) td",
                        "props": "font-size: 18px; font-weight: normal",
                    },
                    {
                        "selector": "tr:nth-of-type(even)",
                        "props": "background : #EEEEEE",
                    },
                ]
            )
            .applymap(avaliar, subset=["Variação", "%"])
            .applymap(negrito, subset=["Variação", "%"])
            .set_properties(subset=[x.columns[0], x.columns[1]], **{"width": "117px"})
            .set_properties(subset=["Variação", "%"], **{"width": "100px"})
            .set_properties(**{"font-size": "24px"})
            .set_properties(**{"font-family": "Helvetica"})
            .format(
                {
                    "%": percent,
                    "Variação": ponto,
                    x.columns[0]: ponto,
                    x.columns[1]: ponto,
                }
            )
        )

        html = bd.to_html()
        htmlimg.screenshot(
            html_str=html, save_as=f"estado_rbft_{nome}.png", size=(1000, 420)
        )

    def estado(tipo):
        es = DF[
            (DF["etit"].isin(estado_etits)) & (DF["eseq"] == 1) & (DF["mes"] <= mes)
        ][["etit", "ano", "mes"]]
        if tipo != 1:
            es = es[es["mes"] == mes]

        estado_a = es[es["ano"] == ano]
        estado_aa = es[es["ano"] == anoa]

        estado_a = estado_a.groupby("etit").size().to_frame().rename(columns={0: ano})
        estado_aa = (
            estado_aa.groupby("etit").size().to_frame().rename(columns={0: anoa})
        )

        estado = pd.concat([estado_a, estado_aa], axis=1)
        estado = estado.fillna(0).astype(int)

        for i in [ano, anoa]:
            estado.loc["Roubo de Carga", i] = estado[
                estado.index.isin([108, 158, 960, 851])
            ].sum()[i]
            estado.loc["Roubo de Veículo_", i] = estado[
                estado.index.isin([107, 307])
            ].sum()[i]
            estado.loc["Furto de Veículo", i] = estado[
                estado.index.isin([101, 301])
            ].sum()[i]

        estado.index = estado.index.map(legenda_est)
        estado = estado[~estado.index.isna()]
        estado = estado.reindex(ordem_est)
        estado = estado.astype(int)
        tabelar(estado)

        if tipo != 1:
            estado = estado.rename(
                columns={ano: f"{m[:3]}/{ano}", anoa: f"{m[:3]}/{anoa}"}
            )

        sty(estado, tipo)

    estado(1)
    estado(2)
    print("RBFT ESTADO GERADO")
