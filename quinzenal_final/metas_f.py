import pandas as pd

from functions import graf_meta, estilo_metas


def metas_f(df, meta, ano, mes, m, quin) -> None:
    q1 = (
        df[(df["mes"] == mes) & (df["ano"] == ano) & (df["quin"] == 1)]
        .groupby("delito_do")
        .size()
        .to_frame()
    )
    q1.loc["LETALIDADE VIOLENTA"] = q1[q1.index.isin([1, 2, 3, 34, 76])][0].sum()
    q1.loc["ROUBO DE RUA"] = q1[q1.index.isin([15, 16, 19])][0].sum()
    q1.rename(
        index={13: "ROUBO DE VEÍCULO", 14: "ROUBO DE CARGA"},
        columns={0: "Realizado<br>1° quinzena"},
        inplace=True,
    )

    metas = pd.merge(meta[m], q1, left_index=True, right_index=True, how="left")
    metas.index.name = None
    metas = metas.rename(columns={m: "Meta do mês"})

    if quin == 2:
        q2 = (
            df[(df["mes"] == mes) & (df["ano"] == ano) & (df["quin"] == quin)]
            .groupby("delito_do")
            .size()
            .to_frame()
        )
        q2.loc["LETALIDADE VIOLENTA"] = q2[q2.index.isin([1, 2, 3, 34, 76])][0].sum()
        q2.loc["ROUBO DE RUA"] = q2[q2.index.isin([15, 16, 19])][0].sum()
        q2.rename(
            index={13: "ROUBO DE VEÍCULO", 14: "ROUBO DE CARGA"},
            columns={0: "Realizado<br>2° quinzena"},
            inplace=True,
        )
        metas = metas.merge(q2, left_index=True, right_index=True, how="left")
        metas["Realizado<br>Mês"] = metas[metas.columns[1]] + metas[metas.columns[2]]
        metas["Variação/Meta"] = metas["Realizado<br>Mês"] - metas["Meta do mês"]
        estilo_metas(metas, "metas", 1000, quin)

    elif quin == 1:
        metas["% da meta"] = round(
            metas[metas.columns[1]] / metas[metas.columns[0]] * 100, 1
        )
        estilo_metas(metas, "metas", 710, quin)
    # meta grafs
    graf_meta(quin, metas.loc["LETALIDADE VIOLENTA"], "LV")
    graf_meta(quin, metas.loc["ROUBO DE RUA"], "RR")
    graf_meta(quin, metas.loc["ROUBO DE VEÍCULO"], "RV")
    graf_meta(quin, metas.loc["ROUBO DE CARGA"], "RC")
