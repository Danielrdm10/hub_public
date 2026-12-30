import glob
import os
import warnings

from .bases import bases
from .risp import risp
from .tables import tables
from .turis import turis
from .pdf import pdf
from .rb_df_estado import estato_rbft
from .message import message

warnings.filterwarnings("ignore")


def app():
    DF, base_dp, arm = bases()
    risp(DF, 1)
    risp(DF, 2)
    tabela_a_aa, tabela_acum_a, tabela_a_ma, procut_m_aa, procut_acum = tables(
        DF, base_dp, arm
    )
    message(tabela_a_aa, tabela_acum_a, tabela_a_ma, procut_m_aa, procut_acum)
    turis(DF)
    estato_rbft(DF)
    pdf()

    for arquivo in glob.glob(os.path.join("./relatorio_estatistico/imagens/", "*")):
        if os.path.isfile(arquivo):
            os.remove(arquivo)

    print("┌───────────────────────────────────────────────────┐")
    print("│    RELATÓRIO ESTATÍSTICO GERADO COM SUCESSO! :)   │")
    print("└───────────────────────────────────────────────────┘")
