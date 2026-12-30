from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from datetime import datetime

from .const import DIR_SAIDA, FONTE_DADOS, ano, m, ma, anoa, ano_ant


def pdf():

    def control(c):
        v = datetime.now()
        c.setFont("Helvetica", 8)
        c.drawString(
            30,
            20,
            f"Controle: {v.hour:02}{v.minute:02}-{v.day}{v.month:02}{str(v.year)[2:]}",
        )

    c = canvas.Canvas(
        f"{DIR_SAIDA}/relatorios_estatisticos/Relatório_estatístico_{m}-{ano}.pdf",
        pagesize=letter,
    )

    def areas_esp(nome, img, tipo, x):
        c.showPage()  # 5 furtos areas turisticas--------------------

        c.drawImage(
            f"./relatorio_estatistico/imagens/{img}.png",
            150,
            20,
            width=353,
            height=636,
            mask="auto",
        )
        c.drawImage(
            "./relatorio_estatistico/imagens_/isp.png",
            390,
            685,
            width=179,
            height=45,
            mask="auto",
        )

        cinza()
        c.roundRect(-10, 740, 320, 30, 10, stroke=0, fill=1)
        c.roundRect(-10, 695, 100, 20, 10, stroke=0, fill=1)
        c.roundRect(210, 660, 200, 15, 5, stroke=0, fill=1)
        preto()
        c.setFont("Helvetica-Bold", 15)
        c.drawString(90, 750, "Áreas Especiais")

        c.setFont("Helvetica", 13)
        c.drawString(25, 700, tipo)

        c.setFont("Helvetica", 11)
        c.drawString(245, 663, nome)

        c.setFont("Helvetica", 7)
        c.drawString(261, 50, texto)
        c.drawString(305, 40, texto3)
        pag(x)
        control(c)

    def cinza():
        c.setFillColor("lightgrey")

    def preto():
        c.setFillColor("black")

    texto = FONTE_DADOS
    texto2 = "*Letalidade Violenta: Homicídio doloso + Lesão corporal seguida de morte + Latrocínio + Morte por Intervenção de agente do Estado + Feminicídio"
    texto3 = "*Roubo de Rua: Roubo a transeunte + Roubo de aparelho celular + Roubo em coletivo"

    def pag(x):
        c.setFont("Helvetica", 7)
        c.drawString(555, 3, f"{x}/9")

    # pagina 1--------------
    c.drawImage(
        "./relatorio_estatistico/imagens_/isp.png",
        80,
        690,
        width=450,
        height=110,
        mask="auto",
    )

    x = 605
    y = 165
    eixo = 330

    # mes com mesmo mes do ano anterior
    c.drawImage(
        "./relatorio_estatistico/imagens/anoant.png",
        20,
        380,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/armas_aa.png",
        20,
        261,
        width=x,
        height=y,
        mask="auto",
    )
    # mes com mes anterior
    c.setFont("Helvetica-Bold", 15)
    c.drawImage(
        "./relatorio_estatistico/imagens/mes_antnt.png",
        20,
        90,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/armas_m_ma.png",
        20,
        -31,
        width=x,
        height=y,
        mask="auto",
    )
    control(c)
    pag(1)

    cinza()
    c.rect(0, 605, 1000, 70, stroke=0, fill=1)
    c.roundRect(-10, 260, 330, 30, 10, stroke=0, fill=1)
    c.roundRect(-10, 550, 330, 30, 10, stroke=0, fill=1)
    preto()
    c.setFont("Helvetica-Bold", 20)
    c.drawString(140, 645, "RELATÓRIO ESTATÍSTICO MENSAL")
    c.setFont("Helvetica-Bold", 15)
    c.drawString(240, 623, f"- {m} de {ano} -")
    c.drawString(30, 560, f"{m} de {ano} x {m} de {anoa}")
    c.drawImage(
        "./relatorio_estatistico/imagens_/isp.png",
        390,
        543,
        width=179,
        height=45,
        mask="auto",
    )
    c.drawString(30, 270, f"{m} de {ano} x {ma} de {ano_ant}")
    c.drawImage(
        "./relatorio_estatistico/imagens_/isp.png",
        390,
        253,
        width=179,
        height=45,
        mask="auto",
    )
    c.setFont("Helvetica", 7)
    c.setFont("Helvetica", 7)
    c.drawString(254, eixo, texto)
    c.drawString(124, eixo - 10, texto2)
    c.drawString(310, eixo - 20, texto3)
    eixo = 39
    c.drawString(254, eixo, texto)
    c.drawString(124, eixo - 10, texto2)
    c.drawString(310, eixo - 20, texto3)

    c.showPage()  # 2--------------

    c.drawImage(
        "./relatorio_estatistico/imagens/acum.png",
        20,
        550,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/armas_acum.png",
        20,
        421,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens_/isp.png",
        390,
        713,
        width=179,
        height=45,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/4anos_acum.png",
        30,
        200,
        width=440,
        height=160,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/4anos_mes.png",
        30,
        10,
        width=440,
        height=160,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens_/isp.png",
        270,
        355,
        width=179,
        height=45,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens_/isp.png",
        270,
        165,
        width=179,
        height=45,
        mask="auto",
    )

    cinza()
    c.roundRect(-10, 720, 330, 30, 10, stroke=0, fill=1)
    c.roundRect(-10, 370, 250, 20, 10, stroke=0, fill=1)
    c.roundRect(-10, 410, 330, 30, 10, stroke=0, fill=1)
    c.roundRect(-10, 180, 250, 20, 10, stroke=0, fill=1)

    preto()
    c.setFont("Helvetica-Bold", 15)
    c.drawString(70, 730, f"Acumulado {ano} x {anoa}")
    c.drawString(10, 420, f"Comparativo: {ano} x {anoa} x {ano - 2} x {ano - 3}")

    c.setFont("Helvetica", 13)
    c.drawString(40, 375, f"Acumulado: Janeiro a {m}")
    c.drawString(80, 185, f"Mês de {m}")

    eixo = 500
    c.setFont("Helvetica", 7)
    c.drawString(254, eixo - 20, texto)
    c.drawString(124, eixo - 30, texto2)
    c.drawString(310, eixo - 40, texto3)
    c.drawString(135, 240, texto)
    c.drawString(5, 230, texto2)
    c.drawString(190, 220, texto3)
    c.drawString(135, 50, texto)
    c.drawString(5, 40, texto2)
    c.drawString(190, 30, texto3)
    pag(2)
    control(c)

    c.showPage()  # 3 rbfr

    cinza()
    c.roundRect(-10, 720, 330, 30, 10, stroke=0, fill=1)
    c.roundRect(-10, 670, 250, 20, 10, stroke=0, fill=1)
    c.roundRect(-10, 450, 250, 20, 10, stroke=0, fill=1)

    preto()
    c.setFont("Helvetica-Bold", 15)
    c.drawString(60, 730, "Roubos e Furtos - Estado")

    c.setFont("Helvetica", 13)
    c.drawString(40, 675, f"Acumulado: Janeiro a {m}")
    c.drawString(80, 455, f"Mês de {m}")

    c.drawImage(
        "./relatorio_estatistico/imagens_/isp.png",
        250,
        655,
        width=179,
        height=45,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens_/isp.png",
        250,
        435,
        width=179,
        height=45,
        mask="auto",
    )

    c.drawImage(
        "./relatorio_estatistico/imagens/estado_rbft_1.png",
        30,
        510,
        width=440,
        height=150,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/estado_rbft_2.png",
        30,
        290,
        width=440,
        height=150,
        mask="auto",
    )

    c.setFont("Helvetica", 7)
    c.drawString(118, 550, texto)
    c.drawString(118, 330, texto)  ####
    pag(3)
    control(c)

    c.showPage()  # 4 risps---------------
    x = 310
    y = 175
    c.drawImage(
        "./relatorio_estatistico/imagens_/isp.png",
        390,
        707,
        width=179,
        height=45,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/Risp 1.png",
        10,
        516,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/Risp 2.png",
        310,
        516,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/Risp 3.png",
        10,
        346,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/Risp 4.png",
        310,
        346,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/Risp 5.png",
        10,
        176,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/Risp 6.png",
        310,
        176,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/Risp 7.png",
        10,
        6,
        width=x,
        height=y,
        mask="auto",
    )

    cinza()
    c.roundRect(-10, 720, 330, 30, 10, stroke=0, fill=1)
    c.roundRect(125, 690, 70, 15, 5, stroke=0, fill=1)
    c.roundRect(425, 690, 70, 15, 5, stroke=0, fill=1)
    c.roundRect(125, 520, 70, 15, 5, stroke=0, fill=1)
    c.roundRect(425, 520, 70, 15, 5, stroke=0, fill=1)
    c.roundRect(125, 350, 70, 15, 5, stroke=0, fill=1)
    c.roundRect(425, 350, 70, 15, 5, stroke=0, fill=1)
    c.roundRect(125, 180, 70, 15, 5, stroke=0, fill=1)
    preto()
    c.setFont("Helvetica-Bold", 15)
    c.drawString(20, 730, f"RISPs - Acumulado de Janeiro a {m}")
    c.setFont("Helvetica", 10)
    c.drawString(144, 694, "RISP 1")
    c.drawString(445, 694, "RISP 2")
    c.drawString(144, 524, "RISP 3")
    c.drawString(445, 524, "RISP 4")
    c.drawString(144, 354, "RISP 5")
    c.drawString(445, 354, "RISP 6")
    c.drawString(144, 184, "RISP 7")
    c.setFont("Helvetica", 7)
    c.drawString(275, 30, texto)
    c.drawString(145, 20, texto2)
    c.drawString(330, 10, texto3)
    pag(4)
    control(c)

    c.showPage()  # 5 risps mes---------------

    c.drawImage(
        "./relatorio_estatistico/imagens/Risp 1_m.png",
        10,
        516,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/Risp 2_m.png",
        310,
        516,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/Risp 3_m.png",
        10,
        346,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/Risp 4_m.png",
        310,
        346,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/Risp 5_m.png",
        10,
        176,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/Risp 6_m.png",
        310,
        176,
        width=x,
        height=y,
        mask="auto",
    )
    c.drawImage(
        "./relatorio_estatistico/imagens/Risp 7_m.png",
        10,
        6,
        width=x,
        height=y,
        mask="auto",
    )
    cinza()
    c.roundRect(-10, 720, 330, 30, 10, stroke=0, fill=1)
    c.roundRect(125, 690, 70, 15, 5, stroke=0, fill=1)
    c.roundRect(425, 690, 70, 15, 5, stroke=0, fill=1)
    c.roundRect(125, 520, 70, 15, 5, stroke=0, fill=1)
    c.roundRect(425, 520, 70, 15, 5, stroke=0, fill=1)
    c.roundRect(125, 350, 70, 15, 5, stroke=0, fill=1)
    c.roundRect(425, 350, 70, 15, 5, stroke=0, fill=1)
    c.roundRect(125, 180, 70, 15, 5, stroke=0, fill=1)
    preto()
    c.setFont("Helvetica-Bold", 15)
    c.drawString(20, 730, f"RISPs - {m}/{anoa} x {m}/{ano}")
    c.setFont("Helvetica", 10)
    c.drawString(144, 694, "RISP 1")
    c.drawString(445, 694, "RISP 2")
    c.drawString(144, 524, "RISP 3")
    c.drawString(445, 524, "RISP 4")
    c.drawString(144, 354, "RISP 5")
    c.drawString(445, 354, "RISP 6")
    c.drawString(144, 184, "RISP 7")
    c.drawImage(
        "./relatorio_estatistico/imagens_/isp.png",
        390,
        707,
        width=179,
        height=45,
        mask="auto",
    )
    c.setFont("Helvetica", 7)
    c.drawString(275, 30, texto)
    c.drawString(145, 20, texto2)
    c.drawString(330, 10, texto3)
    pag(5)
    control(c)

    areas_esp(f"Acumulado Janeiro a {m}", "acum_tur_ft", "Furtos", 6)
    areas_esp(f"{m}/{anoa} x {m}/{ano}", "m_ma_tur_ft", "Furtos", 7)
    areas_esp(f"Acumulado Janeiro a {m}", "acum_tur_rb", "Roubos", 8)
    areas_esp(f"{m}/{anoa} x {m}/{ano}", "m_ma_tur_rb", "Roubos", 9)

    c.save()
