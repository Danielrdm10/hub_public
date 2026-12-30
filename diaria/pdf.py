# from reportlab.lib.pagesizes import letter
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas
from datetime import datetime
from const import DIR_SAIDA, meses


def pdf(ano, mes, dia) -> None:

    def control(c):
        v = datetime.now()
        c.setFont("Helvetica", 8)
        c.drawString(
            510,
            830,
            f"Controle: {v.hour:02}{v.minute:02}-{v.day}{v.month:02}{str(v.year)[2:]}",
        )

    c = canvas.Canvas(
        f"{DIR_SAIDA}/diario/diario_{dia}-{mes:02}-{ano}.pdf",
        pagesize=(21 * cm, 30 * cm),
    )

    def cinza():
        c.setFillColor("lightgrey")

    def preto():
        c.setFillColor("black")

    control(c)
    # pagina 1--------------
    cinza()
    c.rect(0, 670 + 60, 1000, 50, stroke=0, fill=1)
    x = 25

    preto()
    c.setFont("Helvetica-Bold", 15)
    c.drawString(180, 760, "RELATÓRIO ESTATÍSTICO DIÁRIO")
    c.setFont("Helvetica-Bold", 11)
    c.drawString(260, 740, f"- {dia}/{mes:02}/{ano} -")

    c.drawImage("./imagens_/isp.png", 100, 770, width=390, height=90, mask="auto")
    # 1
    cinza()
    c.roundRect(200, 703, 200, 20, 10, stroke=0, fill=1)
    preto()
    c.setFont("Helvetica-Bold", 10)
    c.drawString(255, 710, "Letalidade Violenta")
    c.setFont("Helvetica-Bold", 12)
    c.drawImage("./imagens/LV.jpg", -20, 555, width=330, height=140, mask="auto")
    c.drawImage("./imagens/LV_diario.jpg", 290, 555, width=330, height=140, mask="auto")
    c.drawString(90, 685, "Série histórica mensal")
    c.drawString(390, 685, f"Série diária do mês {meses[mes]}")
    c.drawImage("./imagens_/let.png", 285, 665, width=35, height=35)
    # 2
    cinza()
    c.roundRect(200, 523, 200, 20, 10, stroke=0, fill=1)
    preto()
    c.setFont("Helvetica-Bold", 10)
    c.drawString(260, 530, "Roubo de Veículo")
    c.setFont("Helvetica-Bold", 12)
    c.drawImage("./imagens/RV.jpg", -20, 375, width=330, height=140, mask="auto")
    c.drawImage(
        "./imagens/RV_diario.jpg",
        290,
        375,
        width=330,
        height=140,
        mask="auto",
    )
    c.drawString(90, 505, "Série histórica mensal")
    c.drawString(390, 505, f"Série diária do mês {meses[mes]}")
    c.drawImage("./imagens_/car.png", 285, 485, width=35, height=35)

    # 3
    cinza()
    c.roundRect(200, 343, 200, 20, 10, stroke=0, fill=1)
    preto()
    c.setFont("Helvetica-Bold", 10)
    c.drawString(270, 350, "Roubo de Rua")
    c.setFont("Helvetica-Bold", 12)
    c.drawImage(
        "./imagens/RR.jpg",
        -20,
        195,
        width=330,
        height=140,
        mask="auto",
    )
    c.drawImage(
        "./imagens/RR_diario.jpg",
        290,
        195,
        width=330,
        height=140,
        mask="auto",
    )
    c.drawString(90, 325, "Série histórica mensal")
    c.drawString(390, 325, f"Série diária do mês {meses[mes]}")
    c.drawImage("./imagens_/rua.png", 290, 305, width=25, height=25)

    # 4
    cinza()
    c.roundRect(200, 163, 200, 20, 10, stroke=0, fill=1)
    preto()
    c.setFont("Helvetica-Bold", 10)
    c.drawString(260, 170, "Roubo de Carga")
    c.setFont("Helvetica-Bold", 12)
    c.drawImage(
        "./imagens/RC.jpg",
        -20,
        15,
        width=330,
        height=140,
        mask="auto",
    )
    c.drawImage(
        "./imagens/RC_diario.jpg",
        290,
        15,
        width=330,
        height=140,
        mask="auto",
    )
    c.drawString(90, 145, "Série histórica mensal")
    c.drawString(390, 145, f"Série diária do mês {meses[mes]}")
    c.drawImage("./imagens_/cam.png", 285, 125, width=35, height=35)

    c.save()
