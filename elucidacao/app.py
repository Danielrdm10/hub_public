import pandas as pd
import pyodbc
import time
import psycopg2
import os
from datetime import datetime
import shutil
from dotenv import load_dotenv


load_dotenv()

HOST = os.getenv("DB_HOST")
DATABASE = os.getenv("DB_NAME_BASES")
USER = os.getenv("DB_USER")
PASSWORD = os.getenv("DB_PASS")
TABELA_BASE = os.getenv("TABELA_BASE", "ocorrencias.base_limpa")
DIR_ELUCIDACAO = os.getenv("DIR_ELUCIDACAO", "./saida/elucidacao")
DIR_MDB = os.getenv("DIR_MDB", "./dados/mdb")


def app():
    if datetime.now().month == 1:
        mes_ref = 12
        ano = datetime.now().year - 3
    else:
        mes_ref = datetime.now().month - 1
        ano = datetime.now().year - 2

    if mes_ref <= 6:
        sem = 1
    else:
        sem = 2

    meses = {
        1: "JAN",
        2: "FEV",
        3: "MAR",
        4: "ABR",
        5: "MAI",
        6: "JUN",
        7: "JUL",
        8: "AGO",
        9: "SET",
        10: "OUT",
        11: "NOV",
        12: "DEZ",
    }
    m = meses[mes_ref]

    print(f"MÊS DE REFERÊNCIA: {m}-{ano}")
    print("NOME DO ARQUIVO MDB BAIXADO de 2 ANOS ATRÁS a (SEM EXTENSÃO)")
    arq = input()
    print("--------------------------------------------------")
    print("AGUARDE...")
    time1 = time.time()
    # Função para criar conexão no banco
    if not os.path.exists(
        f"{DIR_ELUCIDACAO}/{ano}_{sem} - Carta do Rio"
    ):
        os.mkdir(
            f"{DIR_ELUCIDACAO}/{ano}_{sem} - Carta do Rio"
        )
    os.mkdir(
        f"{DIR_ELUCIDACAO}/{ano}_{sem} - Carta do Rio/{mes_ref}. {m}"
    )
    shutil.copy(
        f"{DIR_MDB}/{arq}.mdb",
        f"{DIR_ELUCIDACAO}/{ano}_{sem} - Carta do Rio/{mes_ref}. {m}/{arq}.mdb",
    )

    def conecta_db():
        con = psycopg2.connect(
            host=HOST, database=DATABASE, user=USER, password=PASSWORD
        )
        return con

    # Função para consultas no banco
    def consultar_db(sql):
        con = conecta_db()
        cur = con.cursor()
        cur.execute(sql)
        recset = cur.fetchall()
        registros = []
        for rec in recset:
            registros.append(rec)
        df = pd.DataFrame(registros)
        colnames = [desc[0] for desc in cur.description]
        df.columns = colnames
        con.close()
        return df

    def negro(x):
        if x == 3:
            return 1
        else:
            return 0

    def branco(x):
        if x == 1:
            return 1
        else:
            return 0

    def pardo(x):
        if x == 2:
            return 1
        else:
            return 0

    def mulher(x):
        if x == 1:
            return 1
        else:
            return 0

    def homem(x):
        if x == 2:
            return 1
        else:
            return 0

    def menor(x):
        if x < 18:
            return 1
        else:
            return 0

    def femin(x):
        if (
            (x == 7121)
            | (x == 7129)
            | (x == 7042)
            | (x == 7091)
            | (x == 7092)
            | (x == 7093)
            | (x == 7151)
        ):
            return 1
        else:
            return 0

    def hom(x):
        if x == 1:
            return 1
        else:
            return 0

    def lc(x):
        if x == 2:
            return 1
        else:
            return 0

    def latr(x):
        if x == 3:
            return 1
        else:
            return 0

    def ar(x):
        if x == 34:
            return 1
        else:
            return 0

    def situacao(x):
        if (
            (x == "Flagrante Enviado à Justiça")
            | (x == "AAAPAI Enviado à Justiça")
            | (x == "AIAI Enviado à Justiça")
            | (x == "Flagrante Devolv. pela Justiça")
            | (x == "AIAI Enviado à Justiça")
        ):
            return "Elucidado"
        elif (
            (x == "Flagrante Apensado")
            | (x == "Inquérito Apensado")
            | (x == "VPI Apensado")
            | (x == "RO Suspenso")
            | (x == "RO Apensado")
        ):
            return "Excluído"

        elif (
            (x == "VPI Transf.outra DP")
            | (x == "Inquérito Devolv. pela Justiça")
            | (x == "Inquérito Enviado ao MP - Solicita Prazo")
            | (x == "Inquérito Recebido do MP")
            | (x == "Inquérito Trans. DP não Inform")
            | (x == "Inquérito Transf.outra DP")
            | (x == "VPI Em Andamento")
            | (x == "Inquérito Enviado ao MP Sol.( Medida Cautelar)")
            | (x == "VPI Suspenso")
            | (x == "RO Em Andamento")
            | (x == "RO Transf.outra DP")
            | (x == "AIAI Enviado ao MP - Solicita Prazo")
            | (x == "Inquérito Em Andamento")
        ):
            return "Em Andamento"
        else:
            return "**VERIFICAR**"

    caminho_arquivo_mdb = (
        f"{DIR_MDB}/{arq}.mdb"
    )
    string_conexao = (
        f"DRIVER={{Microsoft Access Driver (*.mdb, *.accdb)}};DBQ={caminho_arquivo_mdb}"
    )
    conexao = pyodbc.connect(string_conexao)
    cursor = conexao.cursor()
    cursor.execute(f"SELECT RGOCRONUMERO, SITU FROM {arq}")
    recset = cursor.fetchall()
    registros = []
    for rec in recset:
        registros.append(tuple(rec))
    df = pd.DataFrame(registros)
    colnames = [desc[0] for desc in cursor.description]
    df.columns = colnames

    df["RGOCRONUMERO"] = df["RGOCRONUMERO"].str[:14]
    df.drop_duplicates(subset="RGOCRONUMERO", keep="last", inplace=True)
    df.rename(columns={"RGOCRONUMERO": "rgocronu", "SITU": "SITU_NOVA"}, inplace=True)

    dfant = consultar_db(
        f"SELECT delito_do,situ,mes,circ,aisp,risp,regiao,fmun,rgocronu,vitima,ecor,eida_datf,esex,etit FROM {TABELA_BASE} WHERE ano = {ano} and mes = {mes_ref}"
    )
    dfant = dfant[dfant["delito_do"].isin([1, 2, 3, 34])]
    dfant[["circ", "delito_do", "mes", "aisp", "risp", "regiao"]] = dfant[
        ["circ", "delito_do", "mes", "aisp", "risp", "regiao"]
    ].astype(int)
    dfant.rename(columns={"situ": "SITU_ANTIGA"}, inplace=True)
    dfcont = dfant[dfant["vitima"] == 1]
    dfant.drop_duplicates(subset="rgocronu", keep="last", inplace=True)

    DF = pd.merge(dfant, df, on="rgocronu", how="left")
    DF["observação"] = ""
    DF["data_registro"] = ""
    DF["data_elucidação"] = ""
    DF["data_flagrante"] = ""
    DF["class_final"] = DF["SITU_NOVA"].apply(situacao)

    dfcont["negro"] = dfcont["ecor"].apply(negro)
    dfcont["pardo"] = dfcont["ecor"].apply(pardo)
    dfcont["branco"] = dfcont["ecor"].apply(branco)
    dfcont["mulher"] = dfcont["esex"].apply(mulher)
    dfcont["homem"] = dfcont["esex"].apply(homem)
    dfcont["menor"] = dfcont["eida_datf"].apply(menor)
    dfcont["feminicídio"] = dfcont["etit"].apply(femin)
    dfcont["homicídio"] = dfcont["delito_do"].apply(hom)
    dfcont["Lesão Corporal"] = dfcont["delito_do"].apply(lc)
    dfcont["Latrocínio"] = dfcont["delito_do"].apply(latr)
    dfcont["MIAE"] = dfcont["delito_do"].apply(ar)

    dfnegro = dfcont.groupby("rgocronu")["negro"].sum().reset_index()
    dfpardo = dfcont.groupby("rgocronu")["pardo"].sum().reset_index()
    dfbranco = dfcont.groupby("rgocronu")["branco"].sum().reset_index()
    dfmulher = dfcont.groupby("rgocronu")["mulher"].sum().reset_index()
    dfhomem = dfcont.groupby("rgocronu")["homem"].sum().reset_index()
    dfmenor = dfcont.groupby("rgocronu")["menor"].sum().reset_index()
    dffemin = dfcont.groupby("rgocronu")["feminicídio"].sum().reset_index()
    dfhom = dfcont.groupby("rgocronu")["homicídio"].sum().reset_index()
    dflc = dfcont.groupby("rgocronu")["Lesão Corporal"].sum().reset_index()
    dflatr = dfcont.groupby("rgocronu")["Latrocínio"].sum().reset_index()
    dfmiae = dfcont.groupby("rgocronu")["MIAE"].sum().reset_index()

    dff = pd.merge(DF, dfnegro, on="rgocronu", how="left")
    dff = pd.merge(dff, dfpardo, on="rgocronu", how="left")
    dff = pd.merge(dff, dfbranco, on="rgocronu", how="left")
    dff = pd.merge(dff, dfmulher, on="rgocronu", how="left")
    dff = pd.merge(dff, dfhomem, on="rgocronu", how="left")
    dff = pd.merge(dff, dfmenor, on="rgocronu", how="left")
    dff = pd.merge(dff, dffemin, on="rgocronu", how="left")
    dff = pd.merge(dff, dfhom, on="rgocronu", how="left")
    dff = pd.merge(dff, dflc, on="rgocronu", how="left")
    dff = pd.merge(dff, dflatr, on="rgocronu", how="left")
    dff = pd.merge(dff, dfmiae, on="rgocronu", how="left")

    dff = dff[
        [
            "rgocronu",
            "SITU_ANTIGA",
            "SITU_NOVA",
            "class_final",
            "observação",
            "data_registro",
            "data_elucidação",
            "data_flagrante",
            "mes",
            "circ",
            "aisp",
            "risp",
            "regiao",
            "fmun",
            "vitima",
            "ecor",
            "eida_datf",
            "esex",
            "etit",
            "negro",
            "pardo",
            "branco",
            "mulher",
            "homem",
            "menor",
            "feminicídio",
            "homicídio",
            "Lesão Corporal",
            "Latrocínio",
            "MIAE",
        ]
    ]

    dff.to_excel(
        f"{DIR_ELUCIDACAO}/{ano}_{sem} - Carta do Rio/{mes_ref}. {m}/elucidacao_0{mes_ref}. {m}.xlsx",
        index=False,
    )
    time2 = time.time()
    print("--------------------------------------------------")
    print("ARQUIVOS GERADOS COM SUCESSO NA PASTA:")
    print(
        f"{DIR_ELUCIDACAO}/{ano}_{sem} - Carta do Rio/0{mes_ref}. {m}"
    )
    print("tempo de execução:", round(time2 - time1), "segundos")
    print("--------------------------------------------------")
