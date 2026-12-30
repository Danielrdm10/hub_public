import pandas as pd
import psycopg2

from const import HOST, DATABASE, USER, PASSWORD


def conecta_db():
    con = psycopg2.connect(
        host=HOST,
        database=DATABASE,
        user=USER,
        password=PASSWORD,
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
