from .const import estr, mes, ano, leg, ordem_r, anoa
from .functions import tabelar, tab_img


def risp(DF, tip):

    risp = DF[
        (DF["delito_do"].isin(estr))
        & ((DF["mes"] == mes) if tip == 2 else (DF["mes"] <= mes))
    ][["risp", "delito_do", "ano", "total_rbft"]]

    for i in range(1, 8):
        tot = risp[risp["risp"] == i].pivot_table(
            columns="ano", index="delito_do", aggfunc="size", fill_value=0
        )[[ano, anoa]]
        tot.columns.name = None
        tot.loc["Total de Roubos"] = [
            DF[
                (DF["risp"] == i)
                & (DF["total_rbft"] == 1)
                & (DF["ano"] == ano)
                & ((DF["mes"] == mes) if tip == 2 else (DF["mes"] <= mes))
            ].shape[0],
            DF[
                (DF["risp"] == i)
                & (DF["total_rbft"] == 1)
                & (DF["ano"] == anoa)
                & ((DF["mes"] == mes) if tip == 2 else (DF["mes"] <= mes))
            ].shape[0],
        ]
        tot.loc["Total de Furtos"] = [
            DF[
                (DF["risp"] == i)
                & (DF["total_rbft"] == 2)
                & (DF["ano"] == ano)
                & ((DF["mes"] == mes) if tip == 2 else (DF["mes"] <= mes))
            ].shape[0],
            DF[
                (DF["risp"] == i)
                & (DF["total_rbft"] == 2)
                & (DF["ano"] == anoa)
                & ((DF["mes"] == mes) if tip == 2 else (DF["mes"] <= mes))
            ].shape[0],
        ]
        tot.loc["Letalidade Violenta"] = [
            tot[tot.index.isin([1, 2, 3, 34, 76])].sum()[ano],
            tot[tot.index.isin([1, 2, 3, 34, 76])].sum()[anoa],
        ]
        tot.loc["Roubo de Rua"] = [
            tot[tot.index.isin([15, 16, 19])].sum()[ano],
            tot[tot.index.isin([15, 16, 19])].sum()[anoa],
        ]
        tot = tot.rename(index=leg)
        tot = tot.reindex(ordem_r)
        tabelar(tot)
        tot.fillna(0, inplace=True)
        tot[[ano, anoa, "Variação"]] = tot[[ano, anoa, "Variação"]].astype(int)
        tab_img(tot, f"Risp {i}" if tip == 1 else f"Risp {i}_m", 980, 600, 1, 0, 0, 1)

    print(f"RISP_{tip} GERADO")
