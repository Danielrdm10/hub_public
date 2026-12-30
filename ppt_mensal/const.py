from datetime import datetime
from dateutil.relativedelta import relativedelta
from dotenv import load_dotenv
import os

load_dotenv()

TABELA_BASE = os.getenv("TABELA_BASE", "ocorrencias.base_limpa")
INSTITUICAO = os.getenv("INSTITUICAO", "Nome da Instituição")
RESPONSAVEL = os.getenv("RESPONSAVEL", "Nome do Responsável")
CARGO_RESPONSAVEL = os.getenv("CARGO_RESPONSAVEL", "Cargo")
CONTATO_EMAIL = os.getenv("CONTATO_EMAIL", "contato@example.org")
CONTATO_SITE = os.getenv("CONTATO_SITE", "www.example.org")
CONTATO_SITE_2 = os.getenv("CONTATO_SITE_2", "mapas.example.org")
DIR_SAIDA = os.getenv("DIR_SAIDA", "./saida")
DIR_PARCIAIS = os.getenv("DIR_PARCIAIS", "./dados/parciais")

es = "&nbsp;" * 5
pro = "&nbsp;" * 38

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

# legenda inicial
leg = {
    1: f"{es}Homicídio Doloso",
    2: f"{es}Lesão Corporal Seguida de Morte",
    3: f"{es}Latrocínio",
    34: f"{es}Morte por Intervenção de Agente do Estado",
    76: f"{es}Feminicídio",
    13: "ROUBO DE VEÍCULO",
    14: "ROUBO DE CARGA",
    15: f"{es}Roubo a Transeunte",
    16: f"{es}Roubo em Coletivo",
    19: f"{es}Roubo de Aparelho Celular",
}

ordem = [
    "LETALIDADE VIOLENTA",
    f"{es}Homicídio Doloso",
    f"{es}Lesão Corporal Seguida de Morte",
    f"{es}Latrocínio",
    f"{es}Morte por Intervenção de Agente do Estado",
    f"{es}Feminicídio",
    "ROUBO DE VEÍCULO",
    f"{es}Roubo de Veículo (outros)",
    f"{es}Roubo de Moto",
    "ROUBO DE RUA",
    f"{es}Roubo a Transeunte",
    f"{es}Roubo em Coletivo",
    f"{es}Roubo de Aparelho Celular",
    "ROUBO DE CARGA",
]

lvdeli = [
    f"{es}Homicídio Doloso",
    f"{es}Lesão Corporal Seguida de Morte",
    f"{es}Latrocínio",
    f"{es}Morte por Intervenção de Agente do Estado",
    f"{es}Feminicídio",
    f"{es}Roubo de Veículo (outros)",
    f"{es}Roubo de Moto",
    f"{es}Roubo a Transeunte",
    f"{es}Roubo em Coletivo",
    f"{es}Roubo de Aparelho Celular",
]

LV = [1, 2, 3, 34, 76]
HD = [1]
MIAE = [34]
FEM = [76]
LCSM = [2]
LT = [3]
RR = [15, 16, 19]

RC = [14]
RV = [13]
rank_vars = ["LV", "HD", "MIAE", "LSCM", "LAT", "RR", "RC", "RV"]

DELITOS_SEP = [LV, HD, MIAE, LCSM, LT, RR, RC, RV, FEM]
DELITOS_SEP_ = ["LV", "HD", "MIAE", "LCSM", "LT", "RR", "RC", "RV", "FEM"]

todos_dos = (1, 2, 3, 34, 76, 13, 14, 15, 16, 19, 30, 26)

estr = (1, 2, 3, 34, 76, 13, 14, 15, 16, 19)

var = {
    "pior": {1: "#FF6600", 2: "#b0621e", 3: "pior"},
    "melhor": {1: "#308b9b", 2: "#1e6161", 3: "mel"},
}

prodnomes = [
    "Armas apreendidas",
    "Fuzis apreendidos",
    "Apreensão de drogas",
    "Mandados de prisão",
    "Prisão em flagrante",
    f"Recuperação de veículo{pro}",
]

data_ref = datetime.now() - relativedelta(months=1)
ano = data_ref.year
anoa = ano - 1
mes = data_ref.month
mes_ant = (data_ref - relativedelta(months=1)).month
ano_ant = (data_ref - relativedelta(months=1)).year
ma = meses[mes_ant]
m = meses[mes]

bat = {
    1: "AISP 1 (SG. - Neves)",
    2: "AISP 2 (Botafogo)",
    3: "AISP 3 (Meier)",
    4: "AISP 4 (São Cristovão)",
    5: "AISP 5 (Centro)",
    6: "AISP 6 (Tijuca)",
    7: "AISP 7 (SG. - Alcântara)",
    8: "AISP 8 (C. dos Goytacazes)",
    9: "AISP 9 (Rocha Miranda)",
    10: "AISP 10 (Barra do Piraí)",
    11: "AISP 11 (Nova Friburgo)",
    12: "AISP 12 (Niterói)",
    14: "AISP 14 (Bangu)",
    15: "AISP 15 (Duque de Caxias)",
    16: "AISP 16 (Olaria)",
    17: "AISP 17 (Ilha do Gov.)",
    18: "AISP 18 (Jacarepaguá)",
    19: "AISP 19 (Copacabana)",
    20: "AISP 20 (Nova Iguaçu)",
    21: "AISP 21 (S J de Meriti)",
    22: "AISP 22 (Maré)",
    23: "AISP 23 (Leblon)",
    24: "AISP 24 (Queimados)",
    25: "AISP 25 (Cabo Frio)",
    26: "AISP 26 (Petrópolis)",
    27: "AISP 27 (Santa Cruz)",
    28: "AISP 28 (Volta Redonda)",
    29: "AISP 29 (Itaperuna)",
    30: "AISP 30 (Teresópolis)",
    31: "AISP 31 (Barra da Tijuca)",
    32: "AISP 32 (Macaé)",
    33: "AISP 33 (Angra)",
    34: "AISP 34 (Magé)",
    35: "AISP 35 (Itaboraí)",
    36: "AISP 36 (Sto Ant de Pádua)",
    37: "AISP 37 (Resende)",
    38: "AISP 38 (Três Rios)",
    39: "AISP 39 (Belford Roxo)",
    40: "AISP 40 (Campo Grande)",
    41: "AISP 41 (Irajá)",
    43: "AISP 43 (Paraty)",
}
