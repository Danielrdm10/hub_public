from .defs_aux import variacao
from .const import pro


def produc(tipo, df_, arm, ano, mes, m, mes_ant, ma, prodnomes, anoa):
    if tipo == 1:
        bd_produc = df_[(df_["ano"] >= anoa) & (df_["mes"] == mes)]
        bd_arm = arm[(arm["ano"] >= anoa) & (arm["mes"] == mes)]
    elif tipo == 2:
        bd_produc = df_[(df_["ano"] >= anoa) & (df_["mes"] <= mes)]
        bd_arm = arm[(arm["ano"] >= anoa) & (arm["mes"] <= mes)]
    elif tipo == 3:
        bd_produc = df_[(df_["ano"] == ano) & (df_["mes"] >= mes_ant)]
        bd_arm = arm[(arm["ano"] == ano) & (arm["mes"] >= mes_ant)]
        if mes == 1:
            bd_produc = df_[
                (df_["ano"] == anoa) & (df_["mes"] == 12)
                | (df_["ano"] == ano) & (df_["mes"] == 1)
            ]
            bd_arm = arm[
                (arm["ano"] == anoa) & (arm["mes"] == 12)
                | (arm["ano"] == ano) & (arm["mes"] == 1)
            ]

    if tipo == 3:
        pivot_db = bd_produc[bd_produc["delito_do"].isin([30, 26])].pivot_table(
            index="delito_do", columns="mes", aggfunc="size", fill_value=0
        )
        pivot_db.loc["Prisão em flagrante"] = (
            bd_produc[bd_produc["apf"] == 1].groupby("mes").size()
        )
        pivot_db.loc["Mandados de prisão"] = (
            bd_produc[bd_produc["cmp"] == 1].groupby("mes").size()
        )
        pivot_db.loc["Armas apreendidas"] = bd_arm.groupby("mes").size()
        pivot_db.loc["Fuzis apreendidos"] = (
            bd_arm[bd_arm["especie"] == "fuzil"].groupby("mes").size()
        )
    else:
        pivot_db = bd_produc[bd_produc["delito_do"].isin([30, 26])].pivot_table(
            index="delito_do", columns="ano", aggfunc="size", fill_value=0
        )
        pivot_db.loc["Prisão em flagrante"] = (
            bd_produc[bd_produc["apf"] == 1].groupby("ano").size()
        )
        pivot_db.loc["Mandados de prisão"] = (
            bd_produc[bd_produc["cmp"] == 1].groupby("ano").size()
        )
        pivot_db.loc["Armas apreendidas"] = bd_arm.groupby("ano").size()
        pivot_db.loc["Fuzis apreendidos"] = (
            bd_arm[bd_arm["especie"] == "fuzil"].groupby("ano").size()
        )

    if tipo == 1:
        pivot_db = pivot_db.rename(
            columns={ano: f"{m[:3]}/{ano}", anoa: f"{m[:3]}/{anoa}"}
        )
    if tipo == 2:
        pivot_db = pivot_db.rename(
            columns={ano: f"Jan a {m[:3]}/{ano}", anoa: f"Jan a {m[:3]}/{anoa}"}
        )
    if tipo == 3:
        if mes == 1:
            pivot_db = pivot_db[
                [12, 1]
            ]  # apenas em fevereiro e mudar o abaixo para ano
        pivot_db = pivot_db.rename(
            columns={
                mes_ant: f"{ma[:3]}/{anoa if mes == 1 else ano}",
                mes: f"{m[:3]}/{ano}",
            }
        )

    pivot_db = pivot_db.rename(
        index={26: "Apreensão de drogas", 30: f"Recuperação de veículo{pro}"}
    ).reindex(prodnomes)
    pivot_db.index.name = None
    pivot_db.columns.name = None
    pivot_db = variacao(pivot_db)

    return pivot_db
