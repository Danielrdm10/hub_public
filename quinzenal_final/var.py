from datetime import datetime
from dateutil.relativedelta import relativedelta
from html2image import Html2Image
import pandas as pd
import psycopg2
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_NAME_API = os.getenv("DB_NAME_API")
DB_NAME_AUX = os.getenv("DB_NAME_AUX")
DB_NAME_BASES = os.getenv("DB_NAME_BASES")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_PORT = os.getenv("DB_PORT")
SCHEMA_API = os.getenv("SCHEMA_API", "origem")
TABELA_BASE = os.getenv("TABELA_BASE", "ocorrencias.base_limpa")
DIR_SAIDA = os.getenv("DIR_SAIDA", "./saida")
LINK_QUINZENAL = os.getenv("LINK_QUINZENAL", "")

con = psycopg2.connect(
    host=DB_HOST, database=DB_NAME_API, user=DB_USER, password=DB_PASS
)

con_ba = psycopg2.connect(
    host=DB_HOST, database=DB_NAME_BASES, user=DB_USER, password=DB_PASS
)

con_dw = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME_AUX}"
)


es_ = "&nbsp" * 4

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


ordem = [
    "Letalidade violenta",
    f"{es_}Homicídio doloso",
    f"{es_}Lesão corporal seguida de morte",
    f"{es_}Latrocínio",
    f"{es_}Morte por intervenção de agente do Estado",
    f"{es_}Feminicídio",
    "Roubo de veículo",
    f"{es_}Roubo de veículo (outros)",
    f"{es_}Roubo de veículo (moto)",
    "Roubo de rua",
    f"{es_}Roubo a transeunte",
    f"{es_}Roubo em coletivo",
    f"{es_}Roubo de aparelho celular",
    "Roubo de carga",
]

lvdeli = [
    f"{es_}Homicídio doloso",
    f"{es_}Lesão corporal seguida de morte",
    f"{es_}Latrocínio",
    f"{es_}Morte por intervenção de agente do Estado",
    f"{es_}Feminicídio",
    f"{es_}Roubo de veículo (outros)",
    f"{es_}Roubo de veículo (moto)",
    f"{es_}Roubo a transeunte",
    f"{es_}Roubo em coletivo",
    f"{es_}Roubo de aparelho celular",
]


def datas(quin):
    if quin == 1:
        ano = datetime.now().year
        mes = datetime.now().month
        mesa = (datetime.now() - relativedelta(months=1)).month
        anoa = (datetime.now() - relativedelta(months=1)).year

    elif quin == 2:
        data_ant = datetime.now() - relativedelta(months=1)
        ano = data_ant.year
        mes = data_ant.month
        mesa = (data_ant - relativedelta(months=1)).month
        anoa = (data_ant - relativedelta(months=1)).year

    ma = meses[mesa]
    m = meses[mes]

    return ano, mes, mesa, anoa, ma, m


htmlimg = Html2Image(custom_flags=["--headless"])
htmlimg.output_path = "imagens"

DELITO_DO = {
    1: f"{es_}Homicídio doloso",
    2: f"{es_}Lesão corporal seguida de morte",
    3: f"{es_}Latrocínio",
    76: f"{es_}Feminicídio",
    13: "Roubo de veículo",
    14: "Roubo de carga",
    15: f"{es_}Roubo a transeunte",
    16: f"{es_}Roubo em coletivo",
    19: f"{es_}Roubo de aparelho celular",
    34: f"{es_}Morte por intervenção de agente do Estado",
}

origemrodescr = ["Carta Precatória", "Re Autuação", "PAD"]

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


DELITO_DO = (
    pd.read_sql_query("SELECT * FROM tbls_aux.delito_do", con_dw)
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

LISTA_ETIT = pd.read_sql_query("SELECT * FROM tbls_aux.lista_etit", con_dw)
LISTA_ETIT["dscr"] = LISTA_ETIT["dscr"].str.lower()
DSCR_ETIT = LISTA_ETIT.set_index("dscr").to_dict()["etit"]
AREAS = pd.read_sql_query("SELECT * FROM tbls_aux.areas", con_dw)
