import pandas as pd

from .functions import consultar_db
from .const import ARQ_BASE_ESTADO, TABELA_BASE, ano, mes, ano_ant, mes_ant


def bases():

    DF = consultar_db(
        f"SELECT eseq,etit,delito_do,ano,mes,apf,aaapai,cmp,aisp,risp,total_rbft FROM {TABELA_BASE} WHERE ano >= {ano - 3} AND mes <={mes} AND (delito_do in (1,2,3,34,76,13,14,15,16,19,30,26,31) OR apf = 1 OR cmp = 1 OR (etit in (99,283,101,301,7028,7029,92,98) AND eseq=1) OR total_rbft in (1,2))"
    )
    if mes == 1:
        aux = consultar_db(
            f"SELECT eseq,etit,delito_do,ano,mes,apf,aaapai,cmp,aisp,risp,total_rbft FROM {TABELA_BASE} WHERE ano = {ano_ant} AND mes ={mes_ant} AND (delito_do in (1,2,3,34,76,13,14,15,16,19,30,26,31) OR apf = 1 OR cmp = 1 OR (etit in (99,283,101,301,7028,7029,92,98) AND eseq=1) OR total_rbft in (1,2))"
        )
        DF = pd.concat([DF, aux], axis=0)

    # o delito_do 31 é CMP, problema de contabilizar por variável por delito_do
    base_dp = pd.read_csv(
        ARQ_BASE_ESTADO,
        sep=";",
        usecols=[
            "ano",
            "mes",
            "hom_doloso",
            "hom_por_interv_policial",
            "latrocinio",
            "letalidade_violenta",
            "roubo_rua",
            "roubo_carga",
            "roubo_veiculo",
            "lesao_corp_morte",
            "feminicidio",
        ],
    )

    arm = consultar_db(
        f"SELECT * FROM armas.armas_limpa WHERE ano >= {ano - 3} AND mes <={mes} and tipo_bem = 'arma de fogo'"
    )
    if mes == 1:
        aux = consultar_db(
            f"SELECT * FROM armas.armas_limpa WHERE ano = {ano_ant} AND mes = {mes_ant} and tipo_bem = 'arma de fogo'"
        )
        arm = pd.concat([arm, aux], axis=0)
    return DF, base_dp, arm
