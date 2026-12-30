import pandas as pd

from .const import (
    estr,
    anoa,
    ano,
    mes,
    mes_ant,
    ma,
    m,
    ano_ant,
    ordem,
    colunas,
    dias_ano,
    es,
    dias,
)
from .functions import obs, inc_ant, tabelar, tab_img, style_4anos, produt, est


def tables(DF, base_dp, arm):
    # DATAFRAMES BASE
    df = DF[
        (DF["delito_do"].isin(estr))
        & (DF["ano"] >= anoa)
        & (DF["delito_do"].isin(estr))
    ][["mes", "ano", "delito_do"]]
    df_antigo = DF[(DF["ano"] <= ano - 2) & (DF["delito_do"].isin(estr))][
        ["mes", "ano", "delito_do"]
    ]
    df_antigo_m = DF[
        (DF["ano"] <= ano - 2) & (DF["delito_do"].isin(estr)) & (DF["mes"] == mes)
    ][["mes", "ano", "delito_do"]]

    # para os comparativos dos meses anterior
    todos_meses = base_dp.sort_values(["ano", "mes"], ascending=False)
    todos_meses = todos_meses[1:]
    espec_meses = base_dp[base_dp["mes"] == mes].sort_values("ano", ascending=False)
    espec_meses = espec_meses[1:]
    acum_meses = (
        base_dp[base_dp["mes"] <= mes]
        .groupby("ano")
        .sum()
        .reset_index()
        .sort_values("ano", ascending=False)
    )
    acum_meses = acum_meses[1:]

    # ESTRATEGICOS

    IND_EST_MA = est(mes_ant, ma, ano_ant, 1, df)
    IND_EST_AA = est(mes, m, anoa, 1, df)
    IND_EST_AC = est(mes, m, ano, 2, df)
    IND_EST_AC_AA = est(mes, m, anoa, 2, df)
    IND_EST_A = est(mes, m, ano, 1, df)

    # ESTRAT AA, AAA
    IND_EST_AC_2 = inc_ant(ano - 2, df_antigo)
    IND_EST_AC_3 = inc_ant(ano - 3, df_antigo)
    IND_EST_M_2 = inc_ant(ano - 2, df_antigo_m)
    IND_EST_M_3 = inc_ant(ano - 3, df_antigo_m)

    # TABELA DOS 4 ANOS
    # acum
    tabela_ind_anos = pd.concat(
        [IND_EST_AC, IND_EST_AC_AA, IND_EST_AC_2, IND_EST_AC_3], axis=1
    )
    tabela_ind_anos.rename(
        columns={
            f"Jan a {m[0:3]}/{anoa}": f"{anoa}",
            f"Jan a {m[0:3]}/{ano}": f"{ano}",
        },
        inplace=True,
    )
    tabela_ind_anos.index.name = None
    tabela_ind_anos = tabela_ind_anos.reindex(ordem).astype(int)
    # mes
    tabela_ind_anos_m = pd.concat(
        [IND_EST_A, IND_EST_AA, IND_EST_M_2, IND_EST_M_3], axis=1
    )
    tabela_ind_anos_m.rename(
        columns={f"{m[0:3]}/{anoa}": f"{anoa}", f"{m[0:3]}/{ano}": f"{ano}"},
        inplace=True,
    )
    tabela_ind_anos_m.index.name = None
    tabela_ind_anos_m = tabela_ind_anos_m.reindex(ordem).astype(int)

    ### TABELA MES ATUAL COM O MES ANTERIOR
    tabela_a_ma = pd.concat([IND_EST_A, IND_EST_MA], axis=1)

    tabelar(tabela_a_ma)
    for num, coluna in colunas.items():
        tabela_a_ma.loc[coluna, "Obs"] = obs(num, tabela_a_ma, coluna, todos_meses, 1)

    # tabela_a_ma.drop(columns='Obs',inplace=True) #excluindo observação

    ### TABELA MES ATUAL O MES DO ANO ANTERIOR
    tabela_a_aa = pd.concat([IND_EST_A, IND_EST_AA], axis=1)
    tabelar(tabela_a_aa)
    for num, coluna in colunas.items():
        tabela_a_aa.loc[coluna, "Obs"] = obs(num, tabela_a_aa, coluna, espec_meses, 2)

    ### TABELA ACUM ATUAL COM ANO ANTERIOR
    tabela_acum_a = pd.concat([IND_EST_AC, IND_EST_AC_AA], axis=1)
    tabelar(tabela_acum_a)
    tabela_acum_a.rename(
        columns={
            f"{m[:3]}/{anoa}": f"Jan a {m[:3]}/{anoa}",
            f"{m[:3]}/{ano}": f"Jan a {m[:3]}/{ano}",
        },
        inplace=True,
    )
    for num, coluna in colunas.items():
        tabela_acum_a.loc[coluna, "Obs"] = obs(
            num, tabela_acum_a, coluna, acum_meses, 3
        )
    # exportando imagens das tabelas
    y = 425
    x = 1300
    tab_img(tabela_a_ma, "mes_antnt", x, y, 1, 0, 1, 0)
    tab_img(tabela_a_aa, "anoant", x, y, 1, 0, 1, 0)
    tab_img(tabela_acum_a, "acum", x, y, 1, 0, 1, 0)
    style_4anos(tabela_ind_anos, "4anos_acum")
    style_4anos(tabela_ind_anos_m, "4anos_mes")

    # -----------------------------------------------------------------------------------------------------------------------

    # PRODUTIVIDADE

    df = DF[(DF["delito_do"].isin([30, 26, 31])) | (DF["cmp"] == 1) | (DF["apf"] == 1)][
        ["delito_do", "cmp", "mes", "ano", "apf"]
    ]  # 31 incluido depois
    produtA_m = produt(mes, ano, 1, f"{m[:3]}/{ano}", df, arm)
    produtA_ma = produt(mes_ant, ano_ant, 1, f"{ma[:3]}/{ano_ant}", df, arm)
    produtA_acum = produt(mes, ano, 2, f"Jan a {m[:3]}/{ano}", df, arm)
    produtAA_acum = produt(mes, anoa, 2, f"Jan a {m[:3]}/{anoa}", df, arm)
    produtAA_m = produt(mes, anoa, 1, f"{m[:3]}/{anoa}", df, arm)

    procut_m_ma = pd.concat([produtA_m, produtA_ma], axis=1)
    tabelar(procut_m_ma)
    procut_m_ma["Obs"] = (
        "Média de "
        + round(procut_m_ma[procut_m_ma.columns[0]] / dias_ano[mes], 1)
        .astype(str)
        .str.replace(".", ",")
        + " por dia"
    )
    procut_m_ma.rename(
        index={"Recuperação de veículo": f"Recuperação de veículo{es}"}, inplace=True
    )

    procut_m_aa = pd.concat([produtA_m, produtAA_m], axis=1)
    tabelar(procut_m_aa)
    procut_m_aa["Obs"] = (
        "Média de "
        + round(procut_m_aa[procut_m_aa.columns[0]] / dias_ano[mes], 1)
        .astype(str)
        .str.replace(".", ",")
        + " por dia"
    )
    procut_m_aa.rename(
        index={"Recuperação de veículo": f"Recuperação de veículo{es}"}, inplace=True
    )

    procut_acum = pd.concat([produtA_acum, produtAA_acum], axis=1)
    tabelar(procut_acum)
    procut_acum["Obs"] = (
        "Média de "
        + round(procut_acum[procut_acum.columns[0]] / dias, 1)
        .astype(str)
        .str.replace(".", ",")
        + " por dia"
    )
    procut_acum.rename(
        index={"Recuperação de veículo": f"Recuperação de veículo{es}"}, inplace=True
    )

    x = 1300
    y = 425
    tab_img(procut_m_ma, "armas_m_ma", x, y, 0, 1, 1, 0)
    tab_img(procut_m_aa, "armas_aa", x, y, 0, 1, 1, 0)
    tab_img(procut_acum, "armas_acum", x, y, 0, 1, 1, 0)
    print("TABLES GERADO")

    return tabela_a_aa, tabela_acum_a, tabela_a_ma, procut_m_aa, procut_acum
