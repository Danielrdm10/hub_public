import pandas as pd

from functions import consultar_db
from const import TABELA_BASE, ano, ano_ant, mes_ant
from api import api


def bases():

    DF = consultar_db(
        f"SELECT etit,delito_do,ano,mes,datc,aisp,risp FROM {TABELA_BASE} WHERE ano >= {ano - 1} AND delito_do in (1,2,3,34,76,13,14,15,16,19)"
    )

    # consolidado mes passado está na base?
    x = consultar_db(
        f"SELECT 1 FROM {TABELA_BASE} WHERE ano >= {ano_ant} and mes = {mes_ant} LIMIT 10"
    )

    consolidado = False if x.empty else True

    parcial, parcial_armas = api(consolidado)
    DF = pd.concat([DF, parcial], axis=0)

    # armas atual

    armas = consultar_db(
        f"SELECT ano,mes,datc,especie FROM armas.armas_limpa where ano >= {ano - 1} and tipo_bem = 'arma de fogo'"
    )

    armas = pd.concat([armas, parcial_armas], axis=0)
    armas.especie = armas.especie.str.lower()
    DF.datc = pd.to_datetime(DF.datc)
    armas.datc = pd.to_datetime(armas.datc)

    return DF, armas
