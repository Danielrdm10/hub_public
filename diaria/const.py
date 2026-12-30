from datetime import datetime
from dateutil.relativedelta import relativedelta
from html2image import Html2Image
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

es = "&nbsp" * 37
es_ = "&nbsp" * 4

load_dotenv()

HOST = os.getenv("DB_HOST")
DATABASE = os.getenv("DB_NAME_BASES")
DATABASE_API = os.getenv("DB_NAME_API")
DATABASE_AUX = os.getenv("DB_NAME_AUX")
USER = os.getenv("DB_USER")
PASSWORD = os.getenv("DB_PASS")
SCHEMA_API = os.getenv("SCHEMA_API", "origem")
TABELA_BASE = os.getenv("TABELA_BASE", "ocorrencias.base_limpa")
INSTITUICAO = os.getenv("INSTITUICAO", "Nome da Instituição")
DIR_SAIDA = os.getenv("DIR_SAIDA", "./saida")
DIR_MENSAGENS = os.getenv("DIR_MENSAGENS", "./saida")
LINK_DIARIO = os.getenv("LINK_DIARIO", "")


meses = {
    1: "Janeiro",
    2: "Fevereiro",
    3: "Março",
    4: "Abril",
    5: "Maio",
    6: "Junho",
    7: "Julho",
    8: "Agosto",
    9: "Setembro",
    10: "Outubro",
    11: "Novembro",
    12: "Dezembro",
}


IEC = {
    "MIAE": [34],
    "HD": [1],
    "LV": [1, 2, 3, 34, 76],
    "RR": [15, 16, 19],
    "RV": [13],
    "RC": [14],
}

estr = [1, 2, 3, 34, 76, 13, 15, 16, 19, 14]


dias_ano = {
    1: 31,
    2: 28,
    3: 31,
    4: 30,
    5: 31,
    6: 30,
    7: 31,
    8: 31,
    9: 30,
    10: 31,
    11: 30,
    12: 31,
}

data_ref = datetime.now() - relativedelta(days=1)  ####
ano = data_ref.year
anoa = ano - 1
mes = data_ref.month
dia = data_ref.day
mes_ant = (data_ref - relativedelta(months=1)).month
ano_ant = (data_ref - relativedelta(months=1)).year
ma = meses[mes_ant]
m = meses[mes]
dias = 0
for i in range(1, mes + 1):
    dias = dias + dias_ano[i]


htmlimg = Html2Image(custom_flags=["--headless"])
htmlimg.output_path = "./relatorio_estatistico/imagens"


# variaveis para api

con_api = create_engine(
    f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:5432/{DATABASE_API}"
)
con_aux = create_engine(
    f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:5432/{DATABASE_AUX}"
)

situ_ex = (
    "Carta Precatória Em Andamento",
    "RO Cancelado",
    "Sindicância Disciplinar Enc.Outros Órgãos",
    "Carta Precatória Cumprida",
    "Carta Precatória Trans. DP não Inform",
    "Sindicancia Sumária Em Andamento",
    "Carta Precatória Apensado",
    "Sindicância Disciplinar Em Andamento",
    "Carta Precatória Transf.outra DP",
    "Reserva de RO Cancelado",
    "VPI Cumprida",
    "Sindicância Disciplinar Arquivada DP",
    "Sindicancia Sumária Enc.Outros Órgãos",
    "Sindicância Disciplinar Enviado Corregedoria",
    "SAD - Sindicância Adm Disciplinar Em Andamento",
    "VPI Cancelado",
)

origemrodescr = ["Carta Precatória", "Re Autuação", "PAD"]


DELITO_DO = (
    pd.read_sql_query("SELECT * FROM tbls_aux.delito_do", con_aux)
    .set_index("delito_do")
    .to_dict()["dscr"]
)
DELITO_DO[1] = f"{es_}Homicídio doloso"
DELITO_DO[2] = f"{es_}Lesão corporal seguida de morte"
DELITO_DO[3] = f"{es_}Latrocínio"
DELITO_DO[34] = f"{es_}Morte por intervenção de agente do Estado"
DELITO_DO[76] = f"{es_}Feminicídio"
DELITO_DO[15] = f"{es_}Roubo a transeunte"
DELITO_DO[16] = f"{es_}Roubo em coletivo"
DELITO_DO[19] = f"{es_}Roubo de aparelho celular"

LISTA_ETIT = pd.read_sql_query("SELECT * FROM tbls_aux.lista_etit", con_aux)
LISTA_ETIT["dscr"] = LISTA_ETIT["dscr"].str.lower()
DSCR_ETIT = LISTA_ETIT.set_index("dscr").to_dict()["etit"]
AREAS = pd.read_sql_query("SELECT * FROM tbls_aux.areas", con_aux)
