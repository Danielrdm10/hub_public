import pandas as pd
from const import (
    SCHEMA_API,
    con_api,
    situ_ex,
    origemrodescr,
    AREAS,
    DSCR_ETIT,
    LISTA_ETIT,
    mes,
    ano,
    mes_ant,
    ano_ant,
)


def api(consolidado: bool) -> pd.DataFrame:
    df = pd.read_sql_query(
        f"SELECT * FROM {SCHEMA_API}.procedimento WHERE (EXTRACT(MONTH FROM procdata) = {mes} AND EXTRACT(YEAR FROM procdata) = {ano})",
        con_api,
    )
    if not consolidado:
        mes_anterior = pd.read_sql_query(
            f"SELECT * FROM {SCHEMA_API}.procedimento WHERE (EXTRACT(MONTH FROM procdata) = {mes_ant} AND EXTRACT(YEAR FROM procdata) = {ano_ant})",
            con_api,
        )
        df = pd.concat(df, mes_anterior, axis=0)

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
        f"SELECT * FROM {SCHEMA_API}.ocorrencias WHERE chave in {tuple(df['chave'])}",
        con_api,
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
        con_api,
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

    # armas atual

    armas = pd.read_sql_query(
        f"SELECT * FROM {SCHEMA_API}.armas WHERE chave in {tuple(df['chave'])}", con_api
    )

    armas = armas[
        (armas["patrimoniada"].isna())
        | (
            armas["patrimoniada"].isin(
                ["Não Patrimoniada", "Não Identificada", "Registro Particular"]
            )
        )
    ]
    armas = armas[
        (armas["tipo_bem"] == "Arma de Fogo")
        & (armas["envolvim"].isin(["Apreensão", "Ignorado"]))
    ]
    armas = pd.merge(armas, df[["chave", "aisp", "procdata"]], on="chave", how="left")
    armas = armas.rename(columns={"procdata": "datc"})
    armas["mes"] = armas.datc.dt.month
    armas["ano"] = armas.datc.dt.year
    armas["datc"] = (
        armas.datc.dt.year.astype(str)
        + "-"
        + armas.datc.dt.month.astype(str)
        + "-"
        + armas.datc.dt.day.astype(str)
    )
    armas = armas[["ano", "mes", "datc", "especie"]]

    return parcial_total, armas
