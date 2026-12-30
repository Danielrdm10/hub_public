from datetime import datetime
from dotenv import load_dotenv
import os
import requests

load_dotenv()


def whatsapp(m):
    m = m.replace("<br>", "")
    INSTANCE = os.getenv("WHATSAPP_INSTANCE")
    APIKEY = os.getenv("WHATSAPP_APIKEY")
    NUMBER = os.getenv("WHATSAPP_NUMBER")

    url = f"{os.getenv('WHATSAPP_URL')}/message/sendText/{INSTANCE}"

    headers = {"Content-Type": "application/json", "apikey": APIKEY}

    payload = {"number": NUMBER, "text": m, "delay": 0}

    response = requests.post(url, headers=headers, json=payload)
    if response.status_code != 201:
        print(
            f"erro no envio do whatsapp: {datetime.now()} - ERRO {response.status_code}"
        )
        return
    else:
        print(f"whatsapp enviado - {datetime.now()}")
