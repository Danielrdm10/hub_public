from datetime import datetime
from dateutil.relativedelta import relativedelta
from html2image import Html2Image
from dotenv import load_dotenv
import os

load_dotenv()

TABELA_BASE = os.getenv("TABELA_BASE", "ocorrencias.base_limpa")
INSTITUICAO = os.getenv("INSTITUICAO", "Nome da Instituição")
FONTE_DADOS = os.getenv("FONTE_DADOS", "*Fonte: informe a fonte dos dados no arquivo .env")
DIR_SAIDA = os.getenv("DIR_SAIDA", "./saida")
DIR_MENSAGENS = os.getenv("DIR_MENSAGENS", "./saida")
ARQ_BASE_ESTADO = os.getenv("ARQ_BASE_ESTADO", "./dados/base_estado.csv")

es = "&nbsp" * 37
es_ = "&nbsp" * 4

ETIT = {
    114: "Roubo a Transeunte",
    91: "Roubo de Telefone Celular",
    107: "Roubo de Veículo",
    142: "Roubo no Interior de Transporte Alternativo",
    113: "Roubo no Interior de Coletivo",
    851: "Roubo Parcial de Carga",
    307: "Roubo de Veículo - Moto",
    7161: "Roubo de Mercadorias",
    7029: "Roubo de Bicicleta",
    108: "Roubo de Carga",
    960: "Roubo de Veículo com Carga",
    7089: "Roubo em Transporte Alternativo",
    92: "Furto de Telefone Celular",
    7028: "Furto de Bicicleta",
    98: "Furto a Transeunte",
    99: "Furto no Interior de Coletivo",
    301: "Furto de Veículo - Moto",
    1175: "Furto Parcial de Carga",
    101: "Furto de Veículo",
    283: "Furto no Interior de Transporte Alternativo",
    102: "Furto de Carga",
}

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

leg = {
    1: f"{es_}Homicídio Doloso",
    2: f"{es_}Lesão Corporal Seguida de Morte",
    3: f"{es_}Latrocínio",
    34: f"{es_}Morte por Intervenção de Agente do Estado",
    76: f"{es_}Feminicídio",
    13: "Roubo de Veículo",
    14: "Roubo de Carga",
    50: "Roubo de Rua",
    15: f"{es_}Roubo a Transeunte",
    16: f"{es_}Roubo em Coletivo",
    19: f"{es_}Roubo de Aparelho Celular",
    116: "Letalidade Violenta",
    "Letalidade Violenta": "Letalidade Violenta",
    "Roubo de Rua": "Roubo de Rua",
    "Total de Roubos": "Total de Roubos",
    "Total de Furtos": "Total de Furtos",
}

ordem = [
    "Letalidade Violenta",
    f"{es_}Homicídio Doloso",
    f"{es_}Lesão Corporal Seguida de Morte",
    f"{es_}Latrocínio",
    f"{es_}Morte por Intervenção de Agente do Estado",
    f"{es_}Feminicídio",
    "Roubo de Veículo",
    "Roubo de Rua",
    "Roubo de Carga",
]

ordem_r = [
    "Letalidade Violenta",
    f"{es_}Homicídio Doloso",
    f"{es_}Lesão Corporal Seguida de Morte",
    f"{es_}Latrocínio",
    f"{es_}Morte por Intervenção de Agente do Estado",
    f"{es_}Feminicídio",
    "Roubo de Veículo",
    "Roubo de Rua",
    f"{es_}Roubo a Transeunte",
    f"{es_}Roubo em Coletivo",
    f"{es_}Roubo de Aparelho Celular",
    "Roubo de Carga",
    "Total de Roubos",
    "Total de Furtos",
]


estr = [1, 2, 3, 34, 76, 13, 15, 16, 19, 14]

prodnomes = [
    "Armas apreendidas",
    "Fuzis apreendidos",
    "Apreensão de drogas",
    "Mandados de prisão",
    "Prisão em flagrante",
    "Recuperação de veículo",
]

colunas = {
    8: "Letalidade Violenta",
    3: f"{es_}Homicídio Doloso",
    4: f"{es_}Lesão Corporal Seguida de Morte",
    5: f"{es_}Latrocínio",
    10: "Roubo de Veículo",
    11: "Roubo de Carga",
    9: "Roubo de Rua",
    6: f"{es_}Morte por Intervenção de Agente do Estado",
    7: f"{es_}Feminicídio",
}

area = ["2°BPM", "5°BPM", "18°BPM", "19°BPM", "23°BPM", "31°BPM"]

etits_r = {
    1: [113, 142, 107, 307, 7161],  # não precisa unir
    2: [114, 91, 113, 142, 7089],  # roubo de rua
    3: [113, 142, 7089],  # roubo em coletivo
    4: [107, 307],  # roubo de veículo
    5: [107, 307, 114, 113, 142, 7089, 91, 7029, 7161, 108, 158, 960, 851],  # geral
    6: [108, 158, 960, 851],
}  # roubo de carga

etits_f = {
    1: [99, 283, 101, 301],  # não precisa unir
    2: [98, 92, 99, 283],  # furto de rua
    3: [99, 283],  # furto em coletivo
    4: [101, 301],  # furto de veiculo
    5: [99, 283, 101, 301, 7028, 92, 98, 102, 152, 1175, 965],  # geral
    6: [102, 152, 1175, 965],
}  # furto de carga

lvdeli = [
    f"{es_}Homicídio Doloso",
    f"{es_}Lesão Corporal Seguida de Morte",
    f"{es_}Latrocínio",
    f"{es_}Morte por Intervenção de Agente do Estado",
    f"{es_}Feminicídio",
]

rbdeli = [
    f"{es_}Roubo a Transeunte",
    f"{es_}Roubo em Coletivo",
    f"{es_}Roubo de Aparelho Celular",
]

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

data_ref = datetime.now() - relativedelta(months=1)  ####
ano = data_ref.year
anoa = ano - 1
mes = data_ref.month
mes_ant = (data_ref - relativedelta(months=1)).month
ano_ant = (data_ref - relativedelta(months=1)).year
ma = meses[mes_ant]
m = meses[mes]
dias = 0
for i in range(1, mes + 1):
    dias = dias + dias_ano[i]

htmlimg = Html2Image(custom_flags=["--headless"])
htmlimg.output_path = "./relatorio_estatistico/imagens"
