import pandas as pd

from .connec import consultar_db
from .const import DIR_PARCIAIS, TABELA_BASE, ano, mes, todos_dos, ano_ant, mes_ant
from .defs_aux import get_latest_file


# DATAFRAMES BASE
def get_data(parcial_consolidado, pr):
    if mes == 1:
        df_ = consultar_db(
            f"SELECT delito_do, etit, ano, mes, apf, aaapai, cmp, aisp, risp, circ, total_rbft FROM {TABELA_BASE} WHERE ano >= {ano - 3} AND (mes = 12 or mes = 1) AND (delito_do in {todos_dos} OR apf = 1 OR cmp = 1)"
        )
    else:
        df_ = consultar_db(
            f"SELECT delito_do, etit, ano, mes, apf, aaapai, cmp, aisp, risp, circ, total_rbft FROM {TABELA_BASE} WHERE ano >= {ano - 3} AND mes <={mes} AND (delito_do in {todos_dos} OR apf = 1 OR cmp = 1)"
        )

    df_["ano"] = df_["ano"].astype(int)

    # arquivo recente
    if parcial_consolidado == "parcial":
        df_rec = pd.read_spss(
            get_latest_file(DIR_PARCIAIS),
            convert_categoricals=False,
            usecols=["datc", "etit", "aisp", "vano", "mes", "delito_do"],
        )
        df_rec["datc"] = pd.to_datetime(df_rec["datc"])
        df_rec = df_rec[
            (df_rec["datc"].dt.month == mes) & (df_rec["delito_do"].isin(todos_dos))
        ]
        df_rec.rename(columns={"vano": "ano"}, inplace=True)
        df_rec["ano"] = df_rec["ano"].astype(int)
        df = df_[~((df_["ano"] == {ano}) & (df_["mes"] == mes))]
        df_ = pd.concat([df_rec, df], axis=0)

    arm = pd.DataFrame()
    if pr == "1":
        arm = consultar_db(
            f"SELECT * FROM armas.armas_limpa WHERE ano >= {ano - 3} AND mes <={mes} and tipo_bem = 'arma de fogo'"
        )
        if mes == 1:
            aux = consultar_db(
                f"SELECT * FROM armas.armas_limpa WHERE ano = {ano_ant} AND mes = {mes_ant} and tipo_bem = 'arma de fogo'"
            )
            arm = pd.concat([arm, aux], axis=0)

    meta = pd.read_excel("./meta.xlsx")
    meta["Unnamed: 0"] = meta["Unnamed: 0"].str.upper()
    meta.set_index("Unnamed: 0", inplace=True)

    df_.loc[df_["circ"].isin([72, 73]), "aisp"] = 1  # retroativo da aisp 1

    return df_, arm, meta
