import glob
import os
import warnings

from bases import bases
from grafs import grafs
from graf_diario import grafs_diario
from const import IEC, LINK_DIARIO, ano, mes, dia
from pdf import pdf
from whatsapp import whatsapp

warnings.filterwarnings("ignore")


def app():
    DF, arm = bases()
    for i in IEC:
        grafs(i, DF, False)
        grafs_diario(i, DF, False)
    for i in ["fuzil", "armas"]:
        grafs(i, arm, True)
        grafs_diario(i, arm, True)

    pdf(ano, mes, dia)
    for arquivo in glob.glob(os.path.join("./relatorio_estatistico/imagens/", "*")):
        if os.path.isfile(arquivo):
            os.remove(arquivo)

    whatsapp(
        f"RELATÓRIO DIÁRIO GERADO:\n Acesse: {LINK_DIARIO}"
    )
    for arquivo in glob.glob(os.path.join("imagens/", "*")):
        if os.path.isfile(arquivo):
            os.remove(arquivo)


if __name__ == "__main__":
    app()
