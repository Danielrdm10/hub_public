from functions import style_anos
from var import DELITO_DO, es_, ordem


def anos(df, quin, mes) -> None:
    global DELITO_DO, es_, ordem

    anos = (
        df[(df["quin"] == quin) & (df["mes"] == mes)]
        .pivot_table(index="delito_do", columns="ano", aggfunc="size")
        .fillna(0)
        .astype(int)
    )
    anos.index.name = None
    anos.columns.name = None
    anos.index = anos.index.map(DELITO_DO)
    anos.loc["Roubo de rua"] = anos.loc[
        [
            f"{es_}Roubo a transeunte",
            f"{es_}Roubo em coletivo",
            f"{es_}Roubo de aparelho celular",
        ]
    ].sum()

    # para somar sem dar erro qnd ta zerado
    linhas = [
        f"{es_}Homicídio doloso",
        f"{es_}Lesão corporal seguida de morte",
        f"{es_}Latrocínio",
        f"{es_}Morte por intervenção de agente do Estado",
        f"{es_}Feminicídio",
    ]

    anos.loc["Letalidade violenta"] = anos.reindex(linhas).sum(numeric_only=True)

    anos.loc[f"{es_}Roubo de veículo (outros)"] = (
        df[(df["etit"] == 107) & (df["quin"] == quin) & (df["mes"] == mes)]
        .groupby("ano")
        .size()
    )
    anos.loc[f"{es_}Roubo de veículo (moto)"] = (
        df[(df["etit"] == 307) & (df["quin"] == quin) & (df["mes"] == mes)]
        .groupby("ano")
        .size()
    )
    anos = anos.reindex(ordem)
    style_anos(anos, "anos")
