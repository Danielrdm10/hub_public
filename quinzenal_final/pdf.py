from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from datetime import datetime

from var import DIR_SAIDA


def pdf(quin, ano, m, ma) -> None:

    def control(c):
        v = datetime.now()
        c.setFont("Helvetica", 8)
        c.drawString(
            510,
            770,
            f"Controle: {v.hour:02}{v.minute:02}-{v.day}{v.month:02}{str(v.year)[2:]}",
        )

    c = canvas.Canvas(
        f"{DIR_SAIDA}/quinzenal/{quin}_quinzena_{m}-{ano}.pdf",
        pagesize=letter,
    )

    def cinza():
        c.setFillColor("lightgrey")

    def preto():
        c.setFillColor("black")

    def pag(x):
        c.setFont("Helvetica", 7)
        c.drawString(555, 10, f"{x}/3")

    # pagina 1--------------
    c.drawImage("./imagens_/isp.png", 80, 675, width=450, height=120, mask="auto")

    c.drawImage("./imagens/tabelas.png", 15, 290, width=605, height=260, mask="auto")
    c.drawImage("./imagens/metas.png", 85, 140, width=450, height=140, mask="auto")
    c.drawImage("./imagens_/let.png", 60, 153, width=35, height=35)
    c.drawImage("./imagens_/rua.png", 215, 155, width=25, height=25)
    c.drawImage("./imagens_/car.png", 360, 150, width=35, height=35)
    c.drawImage("./imagens_/cam.png", 513, 155, width=35, height=35)
    c.drawImage("./imagens/metas_LV.png", -5, 40, width=170, height=110, mask="auto")
    c.drawImage("./imagens/metas_RR.png", 145, 40, width=170, height=110, mask="auto")
    c.drawImage("./imagens/metas_RV.png", 295, 40, width=170, height=110, mask="auto")
    c.drawImage("./imagens/metas_RC.png", 445, 40, width=170, height=110, mask="auto")

    control(c)
    pag(1)

    cinza()
    c.rect(0, 605, 1000, 70, stroke=0, fill=1)
    c.roundRect(-10, 550, 330, 30, 10, stroke=0, fill=1)
    c.roundRect(-10, 280, 330, 30, 10, stroke=0, fill=1)
    c.roundRect(25, 140, 110, 15, 5, stroke=0, fill=1)
    c.roundRect(175, 140, 110, 15, 5, stroke=0, fill=1)
    c.roundRect(325, 140, 110, 15, 5, stroke=0, fill=1)
    c.roundRect(475, 140, 110, 15, 5, stroke=0, fill=1)

    preto()
    c.setFont("Helvetica-Bold", 20)
    c.drawString(170, 645, "RELATÓRIO ESTATÍSTICO")
    c.setFont("Helvetica-Bold", 15)
    c.drawString(182, 623, f"- {quin}ª quinzena de {m} de {ano} -")
    c.drawString(30, 560, f"{m} de {ano} x {m} de {ano - 1}")
    c.drawImage("./imagens_/isp.png", 390, 549, width=179, height=44, mask="auto")
    c.drawString(30, 290, f"Parcial da meta mensal ({m})")
    c.drawImage("./imagens_/isp.png", 390, 277, width=179, height=44, mask="auto")
    c.setFont("Helvetica-Bold", 10)
    c.drawString(35, 144, "Letalidade Violenta")
    c.drawString(195, 144, "Roubo de Rua")
    c.drawString(337, 144, "Roubo de Veículo")
    c.drawString(490, 144, "Roubo de Carga")

    c.showPage()  # 2--------------

    c.drawImage("./imagens/anos.png", 15, 470, width=605, height=260, mask="auto")
    c.drawImage("./imagens_/isp.png", 390, 726, width=179, height=44, mask="auto")

    c.drawImage("./imagens_/let.png", 124, 420, width=35, height=35)
    c.drawImage("./imagens_/rua.png", 445, 420, width=25, height=25)
    c.drawImage("./imagens_/car.png", 124, 225, width=35, height=35)
    c.drawImage("./imagens_/cam.png", 444, 227, width=35, height=35)

    c.drawImage("./imagens/LV_s.png", -25, 260, width=340, height=160, mask="auto")
    c.drawImage("./imagens/RR_s.png", 285, 260, width=340, height=160, mask="auto")
    c.drawImage("./imagens/RV_s.png", -25, 70, width=340, height=160, mask="auto")
    c.drawImage("./imagens/RC_s.png", 285, 70, width=340, height=160, mask="auto")
    cinza()
    c.roundRect(-10, 730, 330, 30, 10, stroke=0, fill=1)
    c.roundRect(-10, 460, 330, 30, 10, stroke=0, fill=1)
    c.roundRect(90, 403, 110, 15, 5, stroke=0, fill=1)
    c.roundRect(405, 403, 110, 15, 5, stroke=0, fill=1)
    c.roundRect(90, 213, 110, 15, 5, stroke=0, fill=1)
    c.roundRect(405, 213, 110, 15, 5, stroke=0, fill=1)

    preto()
    c.setFont("Helvetica-Bold", 15)
    c.drawString(10, 740, f"Comparativo anual ({quin}° quinz. de {m})")
    c.drawString(10, 470, f"Série histórica quinzenal ({ano} x {ano - 1})")

    c.setFont("Helvetica-Bold", 10)
    c.drawString(100, 407, "Letalidade Violenta")
    c.drawString(425, 407, "Roubo de Rua")
    c.drawString(102, 217, "Roubo de Veículo")
    c.drawString(422, 217, "Roubo de Carga")

    c.setFont("Helvetica-Bold", 10)

    control(c)
    pag(2)

    c.showPage()  # 3

    c.drawImage("./imagens/LV.png", 0, 520, width=320, height=180, mask="auto")
    c.drawImage("./imagens/RR.png", 290, 520, width=320, height=180, mask="auto")
    c.drawImage("./imagens/RV.png", 0, 325, width=320, height=180, mask="auto")
    c.drawImage("./imagens/RC.png", 290, 325, width=320, height=180, mask="auto")

    c.drawImage("./imagens/p_lv.png", 20, 140, width=270, height=130, mask="auto")
    c.drawImage("./imagens/p_rr.png", 300, 140, width=270, height=130, mask="auto")
    c.drawImage("./imagens/p_rv.png", 20, 0, width=270, height=130, mask="auto")
    c.drawImage("./imagens/p_rc.png", 300, 0, width=270, height=130, mask="auto")

    c.drawImage("./imagens_/let.png", 134, 693, width=35, height=35)
    c.drawImage("./imagens_/rua.png", 440, 695, width=25, height=25)
    c.drawImage("./imagens_/car.png", 134, 495, width=35, height=35)
    c.drawImage("./imagens_/cam.png", 440, 498, width=35, height=35)

    cinza()
    c.roundRect(-10, 730, 330, 30, 10, stroke=0, fill=1)

    c.roundRect(100, 680, 110, 15, 5, stroke=0, fill=1)
    c.roundRect(400, 680, 110, 15, 5, stroke=0, fill=1)
    c.roundRect(100, 485, 110, 15, 5, stroke=0, fill=1)
    c.roundRect(400, 485, 110, 15, 5, stroke=0, fill=1)

    c.roundRect(-10, 290, 330, 30, 10, stroke=0, fill=1)

    c.roundRect(103, 255, 110, 15, 5, stroke=0, fill=1)
    c.roundRect(385, 255, 110, 15, 5, stroke=0, fill=1)
    c.roundRect(103, 115, 110, 15, 5, stroke=0, fill=1)
    c.roundRect(385, 115, 110, 15, 5, stroke=0, fill=1)

    preto()
    c.setFont("Helvetica-Bold", 15)
    c.drawString(
        10, 740, f"Maiores aumentos ({m[:3]}/{str(ano)[2:]} x {ma[:3]}/{str(ano)[2:]})"
    )  #####
    c.drawString(
        10, 300, f"Maiores incidências na {quin}° quinz. de {m[:3]}/{str(ano)[2:]}"
    )

    c.setFont("Helvetica-Bold", 10)
    c.drawString(108, 684, "Letalidade Violenta")
    c.drawString(420, 684, "Roubo de Rua")
    c.drawString(113, 489, "Roubo de Veículo")
    c.drawString(416, 489, "Roubo de Carga")

    c.setFont("Helvetica-Bold", 10)

    c.drawString(113, 259, "Letalidade Violenta")
    c.drawString(405, 259, "Roubo de Rua")
    c.drawString(115, 119, "Roubo de Veículo")
    c.drawString(403, 119, "Roubo de Carga")

    c.setFont("Helvetica-Bold", 5)
    c.drawString(
        30,
        335,
        "A AISP 1 (CISPs 72 e 73) foi incluída na base em janeiro de 2026. Para fins de comparabilidade, essa",
    )
    c.drawString(
        30,
        330,
        "composição, assim como a da AISP 7 (CISPs 74 e 75), foi aplicada retroativamente ao ano anterior.",
    )

    control(c)
    pag(3)

    c.save()
