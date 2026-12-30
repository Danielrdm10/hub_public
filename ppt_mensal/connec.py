import psycopg2
import pandas as pd
from dotenv import load_dotenv
import os

load_dotenv()

HOST = os.getenv("DB_HOST")
DATABASE = os.getenv("DB_NAME_BASES")
USER = os.getenv("DB_USER")
PASSWORD = os.getenv("DB_PASS")


def consultar_db(sql):
    con = psycopg2.connect(
        host=HOST,
        database=DATABASE,
        user=USER,
        password=PASSWORD,
    )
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
