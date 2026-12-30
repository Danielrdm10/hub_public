import pandas as pd
import numpy as np
from datetime import datetime

from functions import consultar_db
from var import *
from whatsapp import whatsapp


def bases(ano, mes) -> pd.DataFrame:
    global AREAS, DSCR_ETIT, LISTA_ETIT, origemrodescr, situ_ex, con

    # verificando se teve carga
    carga = pd.read_sql_query(
        f"SELECT 1 FROM {SCHEMA_API}.log_chaves WHERE (EXTRACT(MONTH FROM data) = {datetime.now().month} and EXTRACT(YEAR FROM data) = {datetime.now().year} and EXTRACT(DAY FROM data) = {datetime.now().day}) LIMIT 10",
        con,
    )
    if len(carga) < 10:
        whatsapp("ERRO NA CARGA do dia:: Não foi possível gerar quinzenal")
        exit()
    del carga

    DF = consultar_db(
        f"SELECT etit,delito_do,ano,mes,datc,aisp,circ,risp FROM {TABELA_BASE} WHERE ano >= {ano - 3} AND delito_do in (1,2,3,34,76,13,14,15,16,19)"
    )
    DF.loc[DF["circ"].isin([72, 73]), "aisp"] = (
        1  # adicionando retroativamente a aisp 1
    )

    ########### adicionando pela API

    df = pd.read_sql_query(
        f"SELECT * FROM {SCHEMA_API}.procedimento WHERE (EXTRACT(MONTH FROM procdata) = {mes} AND EXTRACT(YEAR FROM procdata) = {ano})",
        con,
    )

    df["procdata"] = pd.to_datetime(df["procdata"]).dt.tz_convert("America/Sao_Paulo")
    df = df.sort_values("datahora_ro").drop_duplicates("procnumero", keep="last")
    df = df[~df.situ.isin(situ_ex)]
    df = df[~df.origemrodescr.isin(origemrodescr)]
    df.situ = df.situ.str.lower()
    df["cisp"] = df["dpcirc"].str[:3]
    df["cisp"].replace({"045": "022"}, inplace=True)

    # exclui regiões de fora
    df = df.query(" cisp != 'Un.' ")
    df = df[df["cisp"].notna()]
    df.cisp = df.cisp.astype(int)

    # incluindo regiões
    df["aisp"] = df["cisp"].map(dict(zip(AREAS["cisp"], AREAS["aisp"]))).astype(int)
    df["risp"] = df["cisp"].map(dict(zip(AREAS["cisp"], AREAS["risp"]))).astype(int)

    # desmembrados
    df = df[df.desmembrado_de == " "]
    df = df[df.reautuacao == " "]

    ocor_parc = pd.read_sql_query(
        f"SELECT * FROM {SCHEMA_API}.ocorrencias WHERE chave in {tuple(df['chave'])}", con
    )
    ocor_parc["tpdldescricao"] = (
        ocor_parc["tpdldescricao"]
        .str.lower()
        .replace(r"\s+", " ", regex=True)
        .str.strip()
    )

    ocor_parc["etit"] = ocor_parc["tpdldescricao"].map(DSCR_ETIT)
    ocor_parc["delito_do"] = ocor_parc["etit"].map(
        dict(zip(LISTA_ETIT["etit"], LISTA_ETIT["delito_do"]))
    )
    ocor_parc = pd.merge(
        ocor_parc, LISTA_ETIT[["etit", "contagem"]], on="etit", how="left"
    )
    ocor_parc = pd.merge(
        ocor_parc, df[["chave", "aisp", "risp", "procdata"]], on="chave", how="left"
    )
    ocor_parc = ocor_parc[
        ocor_parc["delito_do"].isin([1, 2, 3, 34, 76, 13, 14, 15, 16, 19])
    ]
    ocor_parc.rename(columns={"procdata": "datc"}, inplace=True)

    ocor_parc["ano"] = ocor_parc["datc"].dt.year
    ocor_parc["mes"] = ocor_parc["datc"].dt.month

    ocorid = ocor_parc[ocor_parc["delito_do"].isin([1, 2, 3, 34, 76])][
        ["ocorid", "delito_do"]
    ]
    vit = pd.read_sql_query(
        f"SELECT * FROM {SCHEMA_API}.qualificadoocorrencias WHERE ocorid in {tuple(ocorid['ocorid'])}",
        con,
    )
    vit = vit[vit["tpevdescricao"].isin(["Vítima", "Opositor"])]
    vit = pd.merge(
        vit,
        ocor_parc[["etit", "ocorid", "delito_do", "aisp", "risp", "datc"]],
        on="ocorid",
        how="left",
    )
    vit["ano"] = vit["datc"].dt.year
    vit["mes"] = vit["datc"].dt.month
    vit = vit[["etit", "delito_do", "ano", "mes", "datc", "aisp", "risp"]]
    ocor_parc = ocor_parc[~(ocor_parc["delito_do"].isin([1, 2, 3, 34, 76]))][
        ["etit", "delito_do", "ano", "mes", "datc", "aisp", "risp"]
    ]
    parcial_total = pd.concat([vit, ocor_parc], axis=0)
    parcial_total["datc"] = parcial_total["datc"].dt.date

    ##########

    DF = pd.concat([DF, parcial_total], axis=0)
    DF[["etit", "delito_do", "ano", "mes", "aisp", "risp"]] = DF[
        ["etit", "delito_do", "ano", "mes", "aisp", "risp"]
    ].astype(int)
    DF["datc"] = pd.to_datetime(DF["datc"])
    DF["quin"] = np.where(DF["datc"].dt.day <= 15, 1, 2)
    DF.loc[(DF["datc"].dt.month == 2) & (DF["datc"].dt.day >= 15), "quin"] = 2

    meta = pd.read_excel("../meta.xlsx")
    meta["Unnamed: 0"] = meta["Unnamed: 0"].str.upper()
    meta.set_index("Unnamed: 0", inplace=True)
    meta.index = meta.index.map(
        {
            "LV": "LETALIDADE VIOLENTA",
            "RR": "ROUBO DE RUA",
            "RC": "ROUBO DE CARGA",
            "RV": "ROUBO DE VEÍCULO",
        }
    )
    return DF, meta
