import os

from dotenv import load_dotenv

from relatorio_estatistico.app import app as re_app
from ppt_mensal.app import app as ppt_app
from elucidacao.app import app as el_app

load_dotenv()


def main():
    print(os.getenv("INSTITUICAO", "Nome da Instituição").center(45))
    print("┌───────────────────────────────────────────┐")
    print("│  Por favor, selecione uma opção abaixo:   │")
    print("├───────────────────────────────────────────┤")
    print("│ 1 - Relatório Estatístico (consolidado)   │")
    print("│ 2 - Apresentação (ppt)                    │")
    print("│ 3 - Taxa de Elucidação                    │")
    print("├───────────────────────────────────────────┤")
    print("│ 0 - Sair                                  │")
    print("└───────────────────────────────────────────┘")

    number = input("Opção: ")
    if number == "0":
        exit()
    elif number == "1":
        re_app()
    elif number == "2":
        ppt_app()
    elif number == "3":
        el_app()
    else:
        print("CÓDIGO INVÁLIDO")
        main()
    main()


if __name__ == "__main__":
    main()
