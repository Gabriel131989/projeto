
from projetointpro import menu_principal as menu_viagens
from guia import menu_guia
from financeiro import menu_financeiro


def menu_principal():
    while True:
        print("\n========== ORGANIZADOR DE VIAGENS ==========")
        print("1 - Gerenciar viagens")
        print("2 - Guia turístico")
        print("3 - Hospedagem e finanças")
        print("4 - Sair")
        print("============================================")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            menu_viagens()

        elif opcao == "2":
            menu_guia()

        elif opcao == "3":
            menu_financeiro()

        elif opcao == "4":
            print("Programa encerrado. Até mais!")
            break

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    menu_principal()
