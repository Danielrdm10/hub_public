import os
import glob
import pandas as pd

from .const import (
    DELITOS_SEP,
    rank_vars,
    mes,
    ano,
    prodnomes,
    anoa,
    meses,
    m,
    estr,
    ordem,
    leg,
    ma,
    DELITOS_SEP_,
    mes_ant,
    var,
)
from .db import get_data
from .defs_aux import exporta
from .meta_graf import meta_graf, tab_meta
from .novo_ppt import ppt
from .pior_melhor import graf_pi_me, pior_melhor
from .produc import produc
from .ranking import ranking
from .serie_temp import gerar_graf_ser_temp, gerar_tabela
from .styles import estilo_indicadores, estilo_metas, estilo_padrao, estilo_produc
from .tab_ind_estr import ind_est


def app():

    while True:
        parcon = {"1": "parcial", "2": "consolidado"}
        print("┌───────────────────────────────────────────┐")
        print("│          Consolidado ou Parcial?          │")
        print("├───────────────────────────────────────────┤")
        print("│ 1 - Parcial                               │")
        print("│ 2 - Consolidado                           │")
        print("└───────────────────────────────────────────┘")
        num = input("Opção: ")

        if num in ["1", "2"]:
            parcial_consolidado = parcon[num]

            if num == "2":
                while True:
                    print("┌───────────────────────────────────────────┐")
                    print("│  Adicionar indicadores de produtividade?  │")
                    print("├───────────────────────────────────────────┤")
                    print("│ 1 - Sim                                   │")
                    print("│ 2 - Não                                   │")
                    print("└───────────────────────────────────────────┘")
                    pr = input("Opção: ")
                    if pr in ["1", "2"]:
                        break
                    else:
                        print("┌───────────────────────────────────────────┐")
                        print("│             Número inválido               │")
                        print("└───────────────────────────────────────────┘")
            else:
                pr = "2"

            break

        else:
            print("┌───────────────────────────────────────────┐")
            print("│             Número inválido               │")
            print("└───────────────────────────────────────────┘")

    print("\n")
    print("aguarde...")

    # banco
    df_, arm, meta = get_data(parcial_consolidado, pr)

    # serie temporal
    for i, j in zip(DELITOS_SEP, DELITOS_SEP_):
        x = gerar_tabela(i, df_, meses, anoa)
        gerar_graf_ser_temp(x, ano, j, meta, mes, anoa)

    # tabelas indicadores estratégicos
    tabs_comp = {}
    for i, j in zip(["tab_aa", "tab_acum", "tab_ma"], range(1, 4)):
        tabs_comp[i] = ind_est(j, df_, estr, mes, ano, mes_ant, m, ma, ordem, leg, anoa)

    for i in tabs_comp:
        x = estilo_indicadores(tabs_comp[i])
        exporta(x, i, 1150, 565)

    # tabela_ind_anos = anos()

    # tabela dos rankings:
    rankings_dels = {}
    for i, j in zip(DELITOS_SEP, rank_vars):
        rankings_dels[j] = ranking(i, df_, mes, ano)

    for i in rankings_dels:
        if not isinstance(rankings_dels[i], pd.DataFrame):
            continue  ##########

        x = estilo_padrao(rankings_dels[i]).applymap(lambda x: "text-align: center;")
        exporta(x, f"P{i}", 540, 280)

    # meta
    realizado, result = tab_meta(meta, ano, tabs_comp["tab_aa"], m)
    x = estilo_metas(result)
    exporta(x, "tab_metas", 750, 280)

    for i in result.index:
        meta_graf(i, realizado, result)

    # produc
    if pr == "1":
        for i in range(1, 4):
            x = produc(i, df_, arm, ano, mes, m, mes_ant, ma, prodnomes, anoa)
            x = estilo_produc(x)
            exporta(x, f"procuc{i}", 1100, 365)

    # pior_melhor
    for i, j in zip(DELITOS_SEP, DELITOS_SEP_):
        x = pior_melhor(i, df_, ano, mes, anoa)
        graf_pi_me(x, var, ano, j, anoa)

    ppt(pr, parcial_consolidado, tabs_comp["tab_acum"])

    for arquivo in glob.glob(os.path.join("./ppt_mensal/imagens_ppt/", "*")):
        if os.path.isfile(arquivo):
            os.remove(arquivo)

    print("┌───────────────────────────────────────────────────┐")
    print("│        APRESENTAÇÃO GERADA COM SUCESSO! :)        │")
    print("└───────────────────────────────────────────────────┘")
