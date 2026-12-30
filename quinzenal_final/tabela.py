import pandas as pd

from var import DELITO_DO, es_, ordem
from functions import style


def tabela(df, quin, mes, ano, m) -> None:

    atual = df[(df["mes"] == mes) & (df["ano"] == ano) & (df["quin"] == quin)]
    atual_ = atual.groupby("delito_do").size()
    ano_passado = df[(df["mes"] == mes) & (df["ano"] == ano - 1) & (df["quin"] == quin)]
    ano_passado_ = ano_passado.groupby("delito_do").size()

    mp = (
        pd.concat([ano_passado_, atual_], axis=1, keys=[f"{m}/{ano - 1}", f"{m}/{ano}"])
        .fillna(0)
        .astype(int)
    )
    mp.index = mp.index.map(DELITO_DO)
    mp.loc[f"{es_}Roubo de veículo (outros)"] = (
        ano_passado[ano_passado["etit"] == 107].shape[0],
        atual[atual["etit"] == 107].shape[0],
    )
    mp.loc[f"{es_}Roubo de veículo (moto)"] = (
        ano_passado[ano_passado["etit"] == 307].shape[0],
        atual[atual["etit"] == 307].shape[0],
    )
    mp.loc["Roubo de rua"] = mp.loc[
        [
            f"{es_}Roubo a transeunte",
            f"{es_}Roubo em coletivo",
            f"{es_}Roubo de aparelho celular",
        ]
    ].sum()
    mp.loc["Letalidade violenta"] = mp.loc[
        [
            f"{es_}Homicídio doloso",
            f"{es_}Lesão corporal seguida de morte",
            f"{es_}Latrocínio",
            f"{es_}Morte por intervenção de agente do Estado",
            f"{es_}Feminicídio",
        ]
    ].sum()

    mp["Variação"] = mp[mp.columns[1]] - mp[mp.columns[0]]
    mp["%"] = round(((mp[mp.columns[1]] / mp[mp.columns[0]]) - 1) * 100, 1)

    mp = mp.reindex(ordem)
    mp.index.name = None
    mp.loc[mp[mp.columns[0]] <= 40, "%"] = 0
    style(mp, "tabelas")
