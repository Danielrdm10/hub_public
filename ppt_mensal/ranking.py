from .const import bat


def ranking(deli, df_, mes, ano):
    agrup = (
        df_[(df_.mes == mes) & (df_.ano == ano) & (df_.delito_do.isin(deli))]
        .groupby("aisp")
        .size()
        .reset_index()
    )
    x = agrup.sort_values(by=0, ascending=False).set_index("aisp").head(4)
    x["% do total"] = (
        round((x[0] / agrup[0].sum() * 100), 0).astype(int).astype(str) + "%"
    )
    if deli in [[1], [1, 2, 3, 34, 76], [34]]:
        x.rename(columns={0: "Vítimas"}, inplace=True)
    else:
        x.rename(columns={0: "Casos"}, inplace=True)
    x.index.name = None
    # x.columns.name = "AISP"
    x.index = x.index.astype(int)
    x.index = x.index.map(bat)
    if x.empty:  ########
        return None  ##########
    x.index = x.index.str.pad(width=31, side="right", fillchar="\u00a0")
    return x
