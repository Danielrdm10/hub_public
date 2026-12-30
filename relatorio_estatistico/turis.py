import pandas as pd

from .const import (
    anoa,
    etits_f,
    etits_r,
    mes,
    mes_ant,
    ano,
    ETIT,
    ano_ant,
    area,
    meses,
    es_,
    htmlimg,
)
from .functions import tabelar, ponto, negrito, avaliar, percent_


def turis(DF):
    proc_df = DF[
        (DF["total_rbft"].isin([1, 2]))
        & (DF["aisp"].isin([2, 5, 19, 23, 31, 18]))
        & (DF["ano"] >= anoa)
    ]

    # areas turisticas
    def tab_tur(tipo, rbft, nome):

        if rbft == 1:
            lab = "Roubo"
            etit = etits_r

        elif rbft == 2:
            lab = "Furto"
            etit = etits_f

        ordemrb = [
            f"{lab} de Rua",
            f"{lab} a Transeunte",
            f"{lab} de Telefone Celular",
            f"{lab} em Coletivo",
            f"{lab} de Veículo_",
            f"{lab} de Veículo",
            f"{lab} de Veículo - Moto",
            f"{lab} de Carga",
            f"{lab} de Mercadorias",
            f"{lab} de Bicicleta",
            f"Total de {lab}s",
        ]

        ordemft = [
            f"{lab} de Rua",
            f"{lab} a Transeunte",
            f"{lab} de Telefone Celular",
            f"{lab} em Coletivo",
            f"{lab} de Veículo_",
            f"{lab} de Veículo",
            f"{lab} de Veículo - Moto",
            f"{lab} de Carga",
            f"{lab} de Bicicleta",
            f"Total de {lab}s",
        ]

        if rbft == 1:
            ordem_ = ordemrb

        elif rbft == 2:
            ordem_ = ordemft

        if tipo == 1:
            proc_ = proc_df.copy()

        elif tipo == 2:  # mes com mes do ano anterior:
            proc_ = proc_df[proc_df["mes"] == mes]

        elif tipo == 3:  # mes com mes passado:
            proc_ = proc_df[
                (proc_df["mes"].isin([mes, mes_ant]))
                & (proc_df["ano"].isin([ano, ano_ant]))
            ]

        proc_.rename(columns={"aisp": "AISP"}, inplace=True)
        proc_["AISP"] = proc_["AISP"].astype(str) + "°BPM"
        proc = proc_[proc_["etit"].isin(etit[5])]
        proc["Delito"] = proc["etit"].map(ETIT)

        if tipo == 3:
            proc_aa = proc[proc["mes"] == mes_ant]
            proc_a = proc[proc["mes"] == mes]
        else:
            proc_aa = proc[proc["ano"] == anoa]
            proc_a = proc[proc["ano"] == ano]

        proc_aa_ag = (
            proc_aa.groupby(["AISP", "Delito"])
            .size()
            .to_frame()
            .reset_index()
            .set_index("AISP")
            .rename(columns={0: anoa})
        )
        proc_a_ag = (
            proc_a.groupby(["AISP", "Delito"])
            .size()
            .to_frame()
            .reset_index()
            .set_index("AISP")
            .rename(columns={0: ano})
        )
        tabela_ft_aa = proc_aa_ag.groupby(["AISP", "Delito"]).sum()
        tabela_ft_a = proc_a_ag.groupby(["AISP", "Delito"]).sum()

        tabelaft_final = pd.concat([tabela_ft_a, tabela_ft_aa], axis=1)

        for i in area:
            if tipo == 3:
                for j, k in zip([ano, ano_ant], [mes, mes_ant]):
                    tabelaft_final.loc[(i, f"Total de {lab}s"), j] = proc_[
                        (proc_["total_rbft"] == rbft)
                        & (proc_["AISP"] == i)
                        & (proc_["mes"] == k)
                    ].shape[0]
                    tabelaft_final.loc[(i, f"{lab} de Rua"), j] = proc[
                        (proc["etit"].isin(etit[2]))
                        & (proc["AISP"] == i)
                        & (proc["mes"] == k)
                    ].shape[0]
                    tabelaft_final.loc[(i, f"{lab} em Coletivo"), j] = proc[
                        (proc["etit"].isin(etit[3]))
                        & (proc["AISP"] == i)
                        & (proc["mes"] == k)
                    ].shape[0]
                    tabelaft_final.loc[(i, f"{lab} de Veículo_"), j] = proc[
                        (proc["etit"].isin(etit[4]))
                        & (proc["AISP"] == i)
                        & (proc["mes"] == k)
                    ].shape[0]
                    tabelaft_final.loc[(i, f"{lab} de Carga"), j] = proc[
                        (proc["etit"].isin(etit[6]))
                        & (proc["AISP"] == i)
                        & (proc["mes"] == k)
                    ].shape[0]

            else:
                for j in [ano, anoa]:
                    tabelaft_final.loc[(i, f"Total de {lab}s"), j] = proc_[
                        (proc_["total_rbft"] == rbft)
                        & (proc_["AISP"] == i)
                        & (proc_["ano"] == j)
                    ].shape[0]
                    tabelaft_final.loc[(i, f"{lab} de Rua"), j] = proc[
                        (proc["etit"].isin(etit[2]))
                        & (proc["AISP"] == i)
                        & (proc["ano"] == j)
                    ].shape[0]
                    tabelaft_final.loc[(i, f"{lab} em Coletivo"), j] = proc[
                        (proc["etit"].isin(etit[3]))
                        & (proc["AISP"] == i)
                        & (proc["ano"] == j)
                    ].shape[0]
                    tabelaft_final.loc[(i, f"{lab} de Veículo_"), j] = proc[
                        (proc["etit"].isin(etit[4]))
                        & (proc["AISP"] == i)
                        & (proc["ano"] == j)
                    ].shape[0]
                    tabelaft_final.loc[(i, f"{lab} de Carga"), j] = proc[
                        (proc["etit"].isin(etit[6]))
                        & (proc["AISP"] == i)
                        & (proc["ano"] == j)
                    ].shape[0]

        if tipo == 3:
            tabelaft_final.rename(
                columns={
                    anoa: f"{meses[mes_ant][:3]}/{ano}",
                    ano: f"{meses[mes][:3]}/{ano}",
                },
                inplace=True,
            )

        elif tipo == 2:
            tabelaft_final.rename(
                columns={
                    anoa: f"{meses[mes][:3]}/{anoa}",
                    ano: f"{meses[mes][:3]}/{ano}",
                },
                inplace=True,
            )

        ord = []
        for i in area:
            for j in ordem_:
                ord.append((i, j))

        tabelaft_final = tabelaft_final.reindex(ord)

        tabelar(tabelaft_final)
        tabelaft_final.fillna(0, inplace=True)
        tabelaft_final = round(tabelaft_final).astype(int)
        tabelaft_final = tabelaft_final.rename(
            index={
                "2°BPM": "2°BPM (Botafogo, Flamengo...)",
                "5°BPM": "5°BPM (Centro, Lapa...)",
                "18°BPM": "18°BPM (Jacarepaguá)",
                "19°BPM": "19°BPM (Copacabana e Leme)",
                "23°BPM": "23°BPM (Ipanema, Leblon...)",
                "31°BPM": "31°BPM (Barra, Recreio...)",
            }
        )

        tabelaft_final = tabelaft_final.rename(
            index={
                "Roubo a Transeunte": f"{es_}Roubo a Transeunte",
                "Roubo de Telefone Celular": f"{es_}Roubo de Telefone Celular",
                "Roubo em Coletivo": f"{es_}Roubo em Coletivo",
                "Roubo de Veículo_": "Roubo de Veículo",
                "Roubo de Veículo": f"{es_}Roubo de Veículo (outros)",
                "Roubo de Veículo - Moto": f"{es_}Roubo de Moto",
                "Furto a Transeunte": f"{es_}Furto a Transeunte",
                "Furto de Telefone Celular": f"{es_}Furto de Telefone Celular",
                "Furto em Coletivo": f"{es_}Furto em Coletivo",
                "Furto de Veículo_": "Furto de Veículo",
                "Furto de Veículo": f"{es_}Furto de Veículo (outros)",
                "Furto de Veículo - Moto": f"{es_}Furto de Moto",
            }
        )
        tabelaft_final.index.names = [None, None]
        sty_tur(tabelaft_final, nome)

    def sty_tur(bd, nome):

        def cor(row):
            if row.name[1] in ["Total de Roubos", "Total de Furtos"]:
                return ["background-color: #AAB29D; font-weight: bold"] * len(row)
            else:
                return [""] * len(row)

        def cor2(row):
            if row.name[1] in [
                f"{es_}Roubo a Transeunte",
                f"{es_}Roubo de Telefone Celular",
                f"{es_}Roubo em Coletivo",
                f"{es_}Roubo de Veículo (outros)",
                f"{es_}Roubo de Moto",
                f"{es_}Furto a Transeunte",
                f"{es_}Furto de Telefone Celular",
                f"{es_}Furto em Coletivo",
                f"{es_}Furto de Veículo (outros)",
                f"{es_}Furto de Moto",
            ]:
                return ["font-size: 11px"] * len(row)
            else:
                return [""] * len(row)

        def bold(row):
            if row.name[1] in [
                "Furto de Rua",
                "Roubo de Rua",
                "Furto de Veículo",
                "Roubo de Veículo",
                "Furto de Carga",
                "Roubo de CargaRoubo de Mercadorias",
                "Furto de Bicicleta",
                "Roubo de Bicicleta",
            ]:
                return ["font-weight: bold"] * len(row)
            else:
                return [""] * len(row)

        x = (
            bd.style.set_table_styles(
                [
                    {
                        "selector": "td",
                        "props": "border-left : 1px solid #1F497D; text-align : center",
                    },
                    {"selector": "th.col_heading", "props": "text-align: center;"},
                    {
                        "selector": "th",
                        "props": "border-bottom : 1px solid #FFFFFF; border-left : 1px solid #FFFFFF; text-align : left; background-color: #1F497D; color: white; font-family : Helvetica",
                    },
                    {"selector": ".row_heading", "props": "width: 250px;"},
                    {
                        "selector": "tr:nth-of-type(odd)",
                        "props": "background : #DCDCDC",
                    },
                    {
                        "selector": "tr:nth-of-type(even)",
                        "props": "background : #EEEEEE",
                    },
                ]
            )
            .applymap(avaliar, subset=["Variação", "%"])
            .applymap(negrito, subset=["Variação", "%"])
            .set_properties(**{"font-size": "15px"})
            .set_properties(subset=["%"], **{"width": "10px"})
            .set_properties(index=None)
            .set_properties(**{"font-family": "Helvetica"})
            .format({"%": percent_, "Variação": ponto, ano: ponto, anoa: ponto})
        )
        x.apply(cor, axis=1)
        x.apply(cor2, axis=1)
        x.apply(bold, axis=1)

        html = x.to_html()
        htmlimg.screenshot(html_str=html, save_as=f"{nome}.png", size=(780, 1700))

    tab_tur(1, 1, "acum_tur_rb")
    tab_tur(2, 1, "m_ma_tur_rb")
    tab_tur(3, 1, "ma_tur_rb")
    tab_tur(1, 2, "acum_tur_ft")
    tab_tur(2, 2, "m_ma_tur_ft")
    tab_tur(3, 2, "ma_tur_ft")
    print("TURIS GERADO")
