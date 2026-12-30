from .const import DIR_MENSAGENS, INSTITUICAO, m, ano, dias, anoa


def message(tabela_a_aa, tabela_acum_a, tabela_a_ma, procut_m_aa, procut_acum):
    indc = dict()
    inda = dict()
    indma = dict()
    indp = dict()
    indpa = dict()

    for i, j in zip(range(9), tabela_a_aa.index):
        indc[i] = tabela_a_aa.loc[j][2:5]
    for i, j in zip(range(9), tabela_acum_a.index):
        inda[i] = tabela_acum_a.loc[j][2:5]
    for i, j in zip(range(9), tabela_a_ma.index):
        indma[i] = tabela_a_ma.loc[j][2:5]
    for i, j in zip(range(6), procut_m_aa.index):
        indp[i] = procut_m_aa.loc[j][2:5]
    for i, j in zip(range(6), procut_acum.index):
        indpa[i] = procut_acum.loc[j][2:5]

    with open(f"{DIR_MENSAGENS}/mensagem_{m}.txt", "w") as res:
        res.write(f"""
    *{INSTITUICAO}*
    -------------------------------------------
    Dados *CONSOLIDADOS* do mês de {m} de {ano}
    -------------------------------------------
    *Letalidade Violenta:* {round(indc[0][1])}% ({indc[0][0]})
    *Homicídio Doloso:* {round(indc[1][1])}% ({indc[1][0]})
    *Feminicídio:* {round(indc[5][1])}% ({indc[5][0]})
    *Morte por Intervenção:* {round(indc[4][1])}% ({indc[4][0]})
    *Latrocínio:* {round(indc[3][1])}% ({indc[3][0]})
    *Roubo de Rua:* {round(indc[7][1])}% ({indc[7][0]})
    *Roubo de Veículo:* {round(indc[6][1])}% ({indc[6][0]})
    *Roubo de Carga:* {round(indc[8][1])}% ({indc[8][0]})
    *Armas de fogo apreendidas:* {round(indp[0][1])}% ({indp[0][0]})
    *Fuzis apreendidos:* {round(indp[1][1])}% ({indp[1][0]})
    *Apreensão de drogas:* {round(indp[2][1])}% ({indp[2][0]})
    *Mandados de prisão:* {round(indp[3][1])}% ({indp[3][0]})
    *Prisão em flagrante:* {round(indp[4][1])}% ({indp[4][0]})

    -------------------------------------------              
    *Pontos de destaque de {m}/{ano}: ({dias} dias de {ano})*
    -------------------------------------------
    > *Letalidade Violenta*:
    - {"Redução" if inda[0][0] < 0 else "Aumento"} de *{round(inda[0][1])}%* no comparativo do acumulado {ano} x {anoa};
    - {"Redução" if indc[0][0] < 0 else "Aumento"} de *{round(indc[0][1])}%* no comparativo do mês de {m} {ano} x {anoa};
    {f"- {inda[0][2]};" if inda[0][2] != "-" else ""}
    {f"- {indc[0][2]};" if indc[0][2] != "-" else ""}
    {f"- {indma[0][2]};" if indma[0][2] != "-" else ""}
    -------------------------------------------
    > *Homicídio Doloso*:
    - {"Redução" if inda[1][0] < 0 else "Aumento"} de *{round(inda[1][1])}%* no comparativo do acumulado {ano} x {anoa};
    - {"Redução" if indc[1][0] < 0 else "Aumento"} de *{round(indc[1][1])}%* no comparativo do mês de {m} {ano} x {anoa};
    {f"- {inda[1][2]};" if inda[1][2] != "-" else ""}
    {f"- {indc[1][2]};" if indc[1][2] != "-" else ""}
    {f"- {indma[1][2]};" if indma[1][2] != "-" else ""}
    -------------------------------------------
    > *Feminicídio*:
    - {"Redução" if inda[5][0] < 0 else "Aumento"} de *{round(inda[5][1])}%* no comparativo do acumulado {ano} x {anoa};
    - {"Redução" if indc[5][0] < 0 else "Aumento"} de *{round(indc[5][1])}%* no comparativo do mês de {m} {ano} x {anoa};
    {f"- {inda[5][2]};" if inda[5][2] != "-" else ""}
    {f"- {indc[5][2]};" if indc[5][2] != "-" else ""}
    {f"- {indma[5][2]};" if indma[5][2] != "-" else ""}
    -------------------------------------------
    > *Morte por Interv. de Agente do Estado*:
    - {"Redução" if inda[4][0] < 0 else "Aumento"} de *{round(inda[4][1])}%* no comparativo do acumulado {ano} x {anoa};
    - {"Redução" if indc[4][0] < 0 else "Aumento"} de *{round(indc[4][1])}%* no comparativo do mês de {m} {ano} x {anoa};
    {f"- {inda[4][2]};" if inda[4][2] != "-" else ""}
    {f"- {indc[4][2]};" if indc[4][2] != "-" else ""}
    {f"- {indma[4][2]};" if indma[4][2] != "-" else ""}
    -------------------------------------------
    > *Roubo de Rua*:
    - {"Redução" if inda[7][0] < 0 else "Aumento"} de *{round(inda[7][1])}%* no comparativo do acumulado {ano} x {anoa};
    - {"Redução" if indc[7][0] < 0 else "Aumento"} de *{round(indc[7][1])}%* no comparativo do mês de {m} {ano} x {anoa};
    {f"- {inda[7][2]};" if inda[7][2] != "-" else ""}
    {f"- {indc[7][2]};" if indc[7][2] != "-" else ""}
    {f"- {indma[7][2]};" if indma[7][2] != "-" else ""}
    -------------------------------------------
    > *Roubo de Veículo*:
    - {"Redução" if inda[6][0] < 0 else "Aumento"} de *{round(inda[6][1])}%* no comparativo do acumulado {ano} x {anoa};
    - {"Redução" if indc[6][0] < 0 else "Aumento"} de *{round(indc[6][1])}%* no comparativo do mês de {m} {ano} x {anoa};
    {f"- {inda[6][2]};" if inda[6][2] != "-" else ""}
    {f"- {indc[6][2]};" if indc[6][2] != "-" else ""}
    {f"- {indma[6][2]};" if indma[6][2] != "-" else ""}
    -------------------------------------------
    > *Roubo de Carga*:
    - {"Redução" if inda[8][0] < 0 else "Aumento"} de *{round(inda[8][1])}%* no comparativo do acumulado {ano} x {anoa};
    - {"Redução" if indc[8][0] < 0 else "Aumento"} de *{round(indc[8][1])}%* no comparativo do mês de {m} {ano} x {anoa};
    {f"- {inda[8][2]};" if inda[8][2] != "-" else ""}
    {f"- {indc[8][2]};" if indc[8][2] != "-" else ""}
    {f"- {indma[8][2]};" if indma[8][2] != "-" else ""}
    -------------------------------------------
    > *Armas apreendidas*:
    - {"Redução" if indpa[0][0] < 0 else "Aumento"} de *{round(indpa[0][1])}%* ({indpa[0][0]}) no total de *armas* no comparativo do acumulado {ano} x {anoa};
    - {"Redução" if indp[0][0] < 0 else "Aumento"} de *{round(indp[0][1])}%* ({indp[0][0]}) no total de *armas*  no comparativo do mês de {m} {ano} x {anoa};
    - {"Redução" if indpa[1][0] < 0 else "Aumento"} de *{round(indpa[1][1])}%* ({indpa[1][0]}) no total de *fuzis* no comparativo do acumulado {ano} x {anoa};
    - {"Redução" if indp[1][0] < 0 else "Aumento"} de *{round(indp[1][1])}%* ({indp[1][0]}) no total de *fuzis* no comparativo do mês de {m} {ano} x {anoa};
    - Arma: {indpa[0][2]} no acumulado
    - Fuzil: {indpa[1][2]} no acumulado
    -------------------------------------------
    > *Apreensão de drogas*:
    - {"Redução" if indpa[2][0] < 0 else "Aumento"} de *{round(indpa[2][1])}%* ({indpa[2][0]}) no comparativo do acumulado {ano} x {anoa};
    - {"Redução" if indp[2][0] < 0 else "Aumento"} de *{round(indp[2][1])}%* ({indp[2][0]})no comparativo do mês de {m} {ano} x {anoa};
    - {indpa[2][2]} no acumulado.
    -------------------------------------------
    > *Prisão em flagrante*:
    - {"Redução" if indpa[4][0] < 0 else "Aumento"} de *{round(indpa[4][1])}%* ({indpa[4][0]}) no comparativo do acumulado {ano} x {anoa};
    - {"Redução" if indp[4][0] < 0 else "Aumento"} de *{round(indp[4][1])}%* ({indp[4][0]})no comparativo do mês de {m} {ano} x {anoa};
    - {indpa[4][2]} no acumulado.

    """)

    def remove_blank_lines(file_path):
        with open(file_path, "r", encoding="Latin-1") as file:
            lines = file.readlines()
        non_blank_lines = [line for line in lines if line.strip()]
        with open(file_path, "w", encoding="Latin-1") as file:
            file.writelines(non_blank_lines)

    remove_blank_lines(f"{DIR_MENSAGENS}/mensagem_{m}.txt")
