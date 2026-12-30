import glob
import os
import warnings
from datetime import datetime

from bases import bases
from pdf import pdf
from tabela import tabela
from anos import anos
from metas_f import metas_f
from piores import piores
from absoluto import absoluto
from serie import serie
from var import LINK_QUINZENAL, datas
from whatsapp import whatsapp


warnings.filterwarnings("ignore")


def app(quin) -> None:

    ano, mes, mesa, anoa, ma, m = datas(quin)
    DF, metas = bases(ano, mes)
    tabela(DF, quin, mes, ano, m)
    anos(DF, quin, mes)
    metas_f(DF, metas, ano, mes, m, quin)

    delitos = [[1, 2, 3, 34, 76], [13], [14], [15, 16, 19]]
    nomes = ["LV", "RV", "RC", "RR"]
    nomes2 = ["p_lv", "p_rv", "p_rc", "p_rr"]
    for i, j in zip(delitos, nomes):
        piores(DF, i, j, mes, ano, mesa, anoa, quin)

    for i, j in zip(delitos, nomes2):
        absoluto(DF, i, j, mes, ano, quin)

    for i, j in zip(delitos, nomes):
        serie(DF, i, j, ano)

    pdf(quin, ano, m, ma)

    for arquivo in glob.glob(os.path.join("imagens/", "*")):
        if os.path.isfile(arquivo):
            os.remove(arquivo)

    whatsapp(
        f"RELATÓRIO DA {quin}° QUINZENA DE {m.upper()} GERADO COM SUCESSO:\n Acesse: {LINK_QUINZENAL}"
    )


if __name__ == "__main__":
    if datetime.now().day == 1:
        app(2)
    if datetime.now().day == 16:
        app(1)
