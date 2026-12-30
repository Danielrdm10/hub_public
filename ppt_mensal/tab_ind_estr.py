from .defs_aux import variacao
import seaborn as sns
from .const import es

sns.set()


def ind_est(tipo, df_, estr, mes, ano, mes_ant, m, ma, ordem, leg, anoa):

    if tipo == 1:
        rv_etit = df_[(df_["mes"] == mes) & (df_["delito_do"].isin([13]))]
        rv_etit = rv_etit.pivot_table(
            index="etit", columns="ano", aggfunc="size", fill_value=0
        )[[anoa, ano]]

        x = df_[(df_["mes"] == mes) & (df_["delito_do"].isin(estr))]
        x = x.pivot_table(
            index="delito_do", columns="ano", aggfunc="size", fill_value=0
        )[[anoa, ano]]

        x.loc["LETALIDADE VIOLENTA"] = x[x.index.isin([1, 2, 3, 34, 76])].sum()
        x.loc["ROUBO DE RUA"] = x[x.index.isin([15, 16, 19])].sum()
        x.loc[f"{es}Roubo de Veículo (outros)"] = rv_etit.loc[107]
        x.loc[f"{es}Roubo de Moto"] = rv_etit.loc[307]
        x = x.rename(columns={ano: f"{m[:3]}/{ano}", anoa: f"{m[:3]}/{anoa}"})

    elif tipo == 2:
        rv_etit = df_[(df_["mes"] <= mes) & (df_["delito_do"].isin([13]))]
        rv_etit = rv_etit.pivot_table(
            index="etit", columns="ano", aggfunc="size", fill_value=0
        )[[anoa, ano]]

        x = df_[(df_["mes"] <= mes) & (df_["delito_do"].isin(estr))]
        x = x.pivot_table(
            index="delito_do", columns="ano", aggfunc="size", fill_value=0
        )[[anoa, ano]]

        x.loc["LETALIDADE VIOLENTA"] = x[x.index.isin([1, 2, 3, 34, 76])].sum()
        x.loc["ROUBO DE RUA"] = x[x.index.isin([15, 16, 19])].sum()
        x.loc[f"{es}Roubo de Veículo (outros)"] = rv_etit.loc[107]
        x.loc[f"{es}Roubo de Moto"] = rv_etit.loc[307]

        x = x.rename(
            columns={ano: f"Jan a {m[:3]}/{ano}", anoa: f"Jan a {m[:3]}/{anoa}"}
        )

    elif tipo == 3:
        if mes == 1:
            rv_etit = df_[
                (
                    (df_["mes"] == 12)
                    & (df_["ano"] == anoa)
                    & (df_["delito_do"].isin([13]))
                )
                | (
                    (df_["mes"] == 1)
                    & (df_["ano"] == ano)
                    & (df_["delito_do"].isin([13]))
                )
            ]
            x = df_[
                (
                    (df_["mes"] == 12)
                    & (df_["ano"] == anoa)
                    & (df_["delito_do"].isin(estr))
                )
                | (
                    (df_["mes"] == 1)
                    & (df_["ano"] == ano)
                    & (df_["delito_do"].isin(estr))
                )
            ]

        else:
            rv_etit = df_[
                (df_["mes"] >= mes_ant)
                & (df_["delito_do"].isin([13]))
                & (df_["ano"] == ano)
            ]
            x = df_[
                (df_["mes"] >= mes_ant)
                & (df_["delito_do"].isin(estr))
                & (df_["ano"] == ano)
            ]

        rv_etit = rv_etit.pivot_table(
            index="etit", columns="mes", aggfunc="size", fill_value=0
        )[[mes_ant, mes]]
        x = x.pivot_table(
            index="delito_do", columns="mes", aggfunc="size", fill_value=0
        )[[mes_ant, mes]]

        x.loc["LETALIDADE VIOLENTA"] = x[x.index.isin([1, 2, 3, 34, 76])].sum()
        x.loc["ROUBO DE RUA"] = x[x.index.isin([15, 16, 19])].sum()
        x.loc[f"{es}Roubo de Veículo (outros)"] = rv_etit.loc[107]
        x.loc[f"{es}Roubo de Moto"] = rv_etit.loc[307]
        x = x.rename(
            columns={
                mes_ant: f"{ma[:3]}/{anoa if mes == 1 else ano}",
                mes: f"{m[:3]}/{ano}",
            }
        )
    x = x.rename(index=leg).reindex(ordem)
    x.index.name = None
    x.columns.name = None
    x = variacao(x)
    return x
