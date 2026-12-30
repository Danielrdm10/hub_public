import os
from html2image import Html2Image


def get_latest_file(folder_path):
    files = [
        f
        for f in os.listdir(folder_path)
        if os.path.isfile(os.path.join(folder_path, f)) and "idm" in f
    ]
    files = [os.path.join(folder_path, f) for f in files]
    if not files:
        return None
    latest_file = max(files, key=os.path.getmtime)
    return latest_file


def exporta(tab_estilo, nome, x, y):
    htmlimg = Html2Image(custom_flags=["--headless"])
    htmlimg.output_path = "./ppt_mensal/imagens_ppt"
    html = tab_estilo.to_html()
    htmlimg.screenshot(html_str=html, save_as=f"{nome}.png", size=(x, y))


def avaliar(value):
    if value > 0:
        color = "#FF6600"
    elif value == 0:
        color = "#CCCCCC"
    else:
        color = "#308b9b"
    return "color: %s; font-weight: bold" % color


def ponto(x):
    return "{:,}".format(x).replace(",", ".")


def percent(valor):
    return f"{valor:.1f}%".replace(".", ",")


def variacao(tab):
    tab["Variação"] = tab[tab.columns[1]] - tab[tab.columns[0]]
    tab["%"] = round(((tab[tab.columns[1]] / tab[tab.columns[0]]) - 1) * 100, 1)
    tab.loc[(tab[tab.columns[0]] < 50) | (tab[tab.columns[1]] < 50), "%"] = 0
    return tab
