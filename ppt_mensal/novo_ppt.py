from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from .const import (
    CARGO_RESPONSAVEL,
    CONTATO_EMAIL,
    CONTATO_SITE,
    CONTATO_SITE_2,
    DIR_SAIDA,
    INSTITUICAO,
    RESPONSAVEL,
    m,
    ano,
    ma,
    es,
    anoa,
)


def ppt(pr, parcial_consolidado, tab_acum):
    apre = Presentation()
    slide = apre.slides.add_slide(apre.slide_layouts[6])
    apre.slide_width = Inches(13)
    fundo = "./ppt_mensal/imagens_/image.jpg"
    fundoini = "./ppt_mensal/imagens_/fundo.jpg"
    IEC = ["Letalidade Violenta", "Roubo de Rua", "Roubo de Veículo", "Roubo de Carga"]
    IEC_N = ["LV", "RR", "RV", "RC"]

    def texto(slide, texto, tam, x, y, larg, alt, cor):
        txBox = slide.shapes.add_textbox(
            Inches(x), Inches(y), Inches(larg), Inches(alt)
        )
        tf = txBox.text_frame
        p = tf.add_paragraph()
        p.text = texto
        p.alignment = PP_ALIGN.CENTER
        font = p.runs[0].font
        font.name = "Bahnschrift"
        font.size = Pt(tam)
        if cor == 1:
            font.color.rgb = RGBColor(255, 255, 255)  # Cor branca
        elif cor == 2:
            font.color.rgb = RGBColor(31, 56, 100)  # cor azul
        elif cor == 3:
            font.color.rgb = RGBColor(127, 127, 127)  # cinza
        elif cor == 4:
            font.color.rgb = RGBColor(48, 139, 155)  # verde
        elif cor == 5:
            font.color.rgb = RGBColor(255, 102, 0)  # vermelho
        font.bold = True

    # 1 primeiro slide
    slide.shapes.add_picture(fundoini, Inches(0), Inches(0), Inches(13), Inches(7.5))
    slide.shapes.add_picture(
        "./ppt_mensal/imagens_/isp.jpg",
        Inches(9.2),
        Inches(6.5),
        Inches(3.7474),
        Inches(1),
    )
    texto(slide, "Indicadores Estratégicos de Criminalidade", 28, 8, 3.3, 2, 1, 1)
    texto(slide, "Panorama Estadual", 46, 7.1, 3.7, 2, 1, 1)
    texto(slide, f"{m[0:3]}/{ano}", 24, 5, 4.48, 2, 1, 1)
    texto(slide, RESPONSAVEL, 36, 1.7, 6, 2, 1, 1)
    texto(slide, CARGO_RESPONSAVEL, 20, 1.7, 6.5, 2, 2, 1)

    def novo_slide(slide, parcial_consolidado):
        slide = apre.slides.add_slide(apre.slide_layouts[6])
        slide.shapes.add_picture(fundo, Inches(0), Inches(0), Inches(13), Inches(1.4))
        texto(
            slide, "Indicadores Estratégicos de Criminalidade", 36, 1.5, -0.3, 10, 2, 1
        )
        texto(slide, f"{m[0:3]}/{ano}", 30, 1.5, 0.3, 10, 2, 1)
        slide.shapes.add_picture(fundo, Inches(0), Inches(7), Inches(13), Inches(0.5))
        texto(slide, "Comparativo SIM", 18, 0, 6.72, 2.5, 2, 1)
        texto(slide, INSTITUICAO, 18, 9.6, 6.72, 3, 2, 1)
        if parcial_consolidado == "parcial":
            texto(
                slide,
                f"*Dados de {m} são parciais(não consolidados)",
                14,
                5.6,
                6.4,
                10,
                2,
                2,
            )
        return slide

    def tabela(tit, parcial_consolidado, arq, pr, proc):
        x = novo_slide(tit, parcial_consolidado)
        x.shapes.add_picture(
            f"./ppt_mensal/imagens_ppt/{arq}.png",
            Inches(1.8),
            Inches(2 if pr == "1" else 2.5),
            Inches(9.9),
            Inches(3.6),
        )
        if pr == "1":
            x.shapes.add_picture(
                f"./ppt_mensal/imagens_ppt/{proc}.png",
                Inches(1.8),
                Inches(5.0),
                Inches(9.5),
                Inches(2.4),
            )
        x.shapes.add_picture(fundo, Inches(0), Inches(7), Inches(13), Inches(0.5))
        texto(x, tit, 36, 1.6, 1.1, 10, 1, 2)  # a figura estava ficando em cima
        texto(x, "Comparativo SIM", 18, 0, 6.72, 2.5, 2, 1)
        texto(x, INSTITUICAO, 18, 9.6, 6.72, 3, 2, 1)

    def sim(tit, parcial_consolidado):
        x = novo_slide(tit, parcial_consolidado)
        x.shapes.add_picture(
            "./ppt_mensal/imagens_ppt/tab_metas.png",
            Inches(3.5),
            Inches(2.1),
            Inches(6.7),
            Inches(2.5),
        )

        for i, j in zip([0.5, 3.5, 6.5, 9.5], IEC):
            x.shapes.add_picture(
                f"./ppt_mensal/imagens_ppt/{j}_meta.png",
                Inches(i),
                Inches(4.5),
                Inches(3),
                Inches(2),
            )

        for i, j in zip([0.8, 3.8, 6.8, 9.8], IEC):
            texto(x, j, 18, i, 4, 2.5, 1, 2)

        texto(x, tit, 36, 1.6, 1.1, 10, 1, 2)

    def serie_temp(tit, parcial_consolidado, tab, delito, arq):

        x = novo_slide(tit, parcial_consolidado)
        x.shapes.add_picture(
            f"./ppt_mensal/imagens_ppt/{arq}.jpg",
            Inches(0),
            Inches(1.7),
            Inches(11),
            Inches(5),
        )
        ind_aa = int(tab.loc[delito].iloc[0])
        ind_a = int(tab.loc[delito].iloc[1])
        dif = ind_a - ind_aa
        difp = str((round(((ind_a / ind_aa) - 1) * 100, 1))) + "%"

        texto(x, "Acumulado", 30, 10.5, 2, 2, 1, 2)
        texto(x, f"Janeiro a {m}", 18, 10.5, 2.4, 2, 1, 2)
        texto(x, f"{anoa}:", 25, 10, 2.9, 1, 1, 2)
        texto(x, f"{ano}:", 25, 10, 3.3, 1, 1, 2)
        texto(x, "Variação:", 25, 10.5, 4.1, 1.3, 1, 2)
        texto(x, f"{ind_aa:,}".replace(",", "."), 25, 11, 2.9, 1, 1, 3)
        texto(x, f"{ind_a:,}".replace(",", "."), 25, 11, 3.3, 1, 1, 3)
        if dif <= 0:
            texto(x, f"{dif:,}".replace(",", "."), 34, 10.5, 4.7, 1.5, 1.5, 4)
            texto(x, f"({difp.replace('.', ',')})", 22, 11, 5.2, 1.5, 1.5, 4)
        else:
            texto(x, f"{dif:,}".replace(",", "."), 34, 10.5, 4.7, 1.5, 1.5, 5)
            texto(x, f"({difp.replace('.', ',')})", 22, 11, 5.2, 1.5, 1.5, 5)

        texto(x, tit, 36, 1.6, 1.1, 10, 1, 2)

    def desagregado(tab):
        x = novo_slide("hd_miae", parcial_consolidado)
        x.shapes.add_picture(
            "./ppt_mensal/imagens_ppt/HD.jpg",
            Inches(6.2),
            Inches(2.2),
            Inches(6.7),
            Inches(2.85),
        )
        x.shapes.add_picture(
            "./ppt_mensal/imagens_ppt/MIAE.jpg",
            Inches(0),
            Inches(2.2),
            Inches(6.7),
            Inches(2.85),
        )
        texto(x, "Morte por Intervenção de Agente do Estado", 18, 1.5, 1.8, 4, 1, 2)
        texto(x, "Homicídio Doloso", 18, 8.1, 1.8, 3, 1, 2)
        indaahd = int(tab.loc[f"{es}Homicídio Doloso"].iloc[0])
        indahd = int(tab.loc[f"{es}Homicídio Doloso"].iloc[1])
        indaami = int(tab.loc[f"{es}Morte por Intervenção de Agente do Estado"].iloc[0])
        indami = int(tab.loc[f"{es}Morte por Intervenção de Agente do Estado"].iloc[1])
        difmi = indami - indaami  # diferentça de miae
        difmip = (
            str((round(((indami / indaami) - 1) * 100, 1))) + "%"
        )  # diferença de miae
        difhd = indahd - indaahd  # diferentça de dh
        difhdp = (
            str((round(((indahd / indaahd) - 1) * 100, 1))) + "%"
        )  # diferença de hd

        # layout
        texto(x, "Acumulado", 17, 1.35, 4.9, 2, 1, 2)
        texto(x, f"{anoa}:", 17, 1, 5.2, 2, 1, 2)
        texto(x, f"{ano}:", 17, 1, 5.5, 2, 1, 2)
        texto(x, "Variação", 17, 3, 4.9, 2, 1, 2)
        texto(x, f"{indaami:,}".replace(",", "."), 17, 1.7, 5.2, 2, 1, 3)
        texto(x, f"{indami:,}".replace(",", "."), 17, 1.7, 5.5, 2, 1, 3)
        if difmi <= 0:
            texto(x, f"{difmi:,}".replace(",", "."), 28, 3.5, 5.2, 1.5, 1, 4)
            texto(x, f"({difmip.replace('.', ',')})", 17, 3.8, 5.6, 1.5, 1, 4)
        else:
            texto(x, f"{difmi:,}".replace(",", "."), 28, 3.5, 5.2, 1.5, 1, 5)
            texto(x, f"({difmip.replace('.', ',')})", 17, 3.8, 5.6, 1.5, 1, 5)

        texto(x, "Acumulado", 17, 7.5, 4.9, 2, 1, 2)
        texto(x, f"{anoa}:", 17, 7.15, 5.2, 2, 1, 2)
        texto(x, f"{ano}:", 17, 7.15, 5.5, 2, 1, 2)
        texto(x, "Variação", 17, 9.5, 4.9, 2, 1, 2)
        texto(x, f"{indaahd:,}".replace(",", "."), 17, 7.85, 5.2, 2, 1, 3)
        texto(x, f"{indahd:,}".replace(",", "."), 17, 7.85, 5.5, 2, 1, 3)
        if difhd <= 0:
            texto(x, f"{difhd:,}".replace(",", "."), 28, 10, 5.2, 1.5, 1, 4)
            texto(x, f"({difhdp.replace('.', ',')})", 17, 10.3, 5.6, 1.5, 1, 4)
        else:
            texto(x, f"{difhd:,}".replace(",", "."), 28, 10, 5.2, 1.5, 1, 5)
            texto(x, f"({difhdp.replace('.', ',')})", 17, 10.3, 5.6, 1.5, 1, 5)

        texto(x, "Letalidade Violenta", 36, 1.6, 1.1, 10, 1, 2)

    def melhor_pior(tit, parcial_consolidado, leg):
        x = novo_slide(tit, parcial_consolidado)
        x.shapes.add_picture(
            f"./ppt_mensal/imagens_ppt/_{tit}_mel.png",
            Inches(0.2),
            Inches(3.2),
            Inches(6),
            Inches(2.9),
        )
        x.shapes.add_picture(
            f"./ppt_mensal/imagens_ppt/_{tit}_pior.png",
            Inches(6.5),
            Inches(3.2),
            Inches(6),
            Inches(2.9),
        )
        texto(x, "Maiores quedas", 24, 2.2, 2.3, 2.5, 1, 2)
        texto(x, "Maiores aumentos", 24, 8.3, 2.3, 2.5, 1, 2)
        texto(x, f"Acumulado Janeiro a {m} - {anoa}x{ano}", 20, 5.4, 1.7, 2.5, 1, 2)
        texto(x, leg, 36, 1.6, 1.1, 10, 1, 2)

    def maiores():
        x = novo_slide("maiores", parcial_consolidado)

        x.shapes.add_picture(
            "./ppt_mensal/imagens_ppt/PLV.png",
            Inches(0.6),
            Inches(2.35),
            Inches(4.4),
            Inches(2.1),
        )
        texto(x, "Letalidade Violenta", 23, 1.3, 1.7, 2.5, 1, 2)
        x.shapes.add_picture(
            "./ppt_mensal/imagens_ppt/PHD.png",
            Inches(4.6),
            Inches(2.35),
            Inches(4.4),
            Inches(2.1),
        )
        texto(x, "Homicídio Doloso", 23, 5.3, 1.7, 2.5, 1, 2)
        x.shapes.add_picture(
            "./ppt_mensal/imagens_ppt/PMIAE.png",
            Inches(8.6),
            Inches(2.35),
            Inches(4.4),
            Inches(2.1),
        )
        texto(x, "MIAE", 23, 9.3, 1.7, 2.5, 1, 2)
        x.shapes.add_picture(
            "./ppt_mensal/imagens_ppt/PRV.png",
            Inches(0.6),
            Inches(4.6),
            Inches(4.4),
            Inches(2.1),
        )
        texto(x, "Roubo de Veículo", 23, 1.3, 3.95, 2.5, 1, 2)
        x.shapes.add_picture(
            "./ppt_mensal/imagens_ppt/PRR.png",
            Inches(4.6),
            Inches(4.6),
            Inches(4.4),
            Inches(2.1),
        )
        texto(x, "Roubo de Rua", 23, 5.3, 3.95, 2.5, 1, 2)
        x.shapes.add_picture(
            "./ppt_mensal/imagens_ppt/PRC.png",
            Inches(8.6),
            Inches(4.6),
            Inches(4.4),
            Inches(2.1),
        )
        texto(x, "Roubo de Carga", 23, 9.3, 3.95, 2.5, 1, 2)

        texto(x, f"Maiores índices para {m}/{ano}", 36, 1.6, 1.1, 10, 1, 2)

    sim("Meta(SIM) x Realizado", parcial_consolidado)

    tabela(
        f"Comparativo: {m} de {anoa} e {ano}",
        parcial_consolidado,
        "tab_aa",
        pr,
        "procuc1",
    )

    tabela(
        f"Comparativo: {ma} x {m} de {ano}",
        parcial_consolidado,
        "tab_ma",
        pr,
        "procuc3",
    )

    tabela(
        f"Comparativo: Acumulado Janeiro a {m} de {ano}",
        parcial_consolidado,
        "tab_acum",
        pr,
        "procuc2",
    )

    serie_temp(
        "Letalidade Violenta",
        parcial_consolidado,
        tab_acum,
        "LETALIDADE VIOLENTA",
        "LV",
    )
    desagregado(tab_acum)
    serie_temp(
        "Roubo de Veículo", parcial_consolidado, tab_acum, "ROUBO DE VEÍCULO", "RV"
    )
    serie_temp("Roubo de Rua", parcial_consolidado, tab_acum, "ROUBO DE RUA", "RR")
    serie_temp("Roubo de Carga", parcial_consolidado, tab_acum, "ROUBO DE CARGA", "RC")

    for i, j in zip(IEC, IEC_N):
        melhor_pior(j, parcial_consolidado, i)

    maiores()

    # final
    final = apre.slides.add_slide(apre.slide_layouts[6])
    final.shapes.add_picture(fundo, Inches(0), Inches(0), Inches(13), Inches(7.5))
    texto(final, "Obrigada!", 66, 5, 2.6, 3, 2, 1)
    texto(final, CONTATO_EMAIL, 18, 5, 5, 3, 2, 3)
    texto(final, CONTATO_SITE, 18, 5, 5.3, 3, 2, 3)
    texto(final, CONTATO_SITE_2, 18, 5, 5.6, 3, 2, 3)

    if parcial_consolidado == "parcial":
        apre.save(f"{DIR_SAIDA}/APRESENTAÇÕES/apr_{m}_{ano}_parcial.pptx")
    else:
        if pr == "1":
            apre.save(
                f"{DIR_SAIDA}/APRESENTAÇÕES/apr_{m}_{ano}_consolidado_prod.pptx"
            )
        elif pr == "2":
            apre.save(f"{DIR_SAIDA}/APRESENTAÇÕES/apr_{m}_{ano}_consolidado.pptx")
    # apre.save(f'teste.pptx')
