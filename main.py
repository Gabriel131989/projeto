import subprocess
import sys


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
            subprocess.run([sys.executable, "projetointpro.py"])

        elif opcao == "2":
            subprocess.run([sys.executable, "guia.py"])

        elif opcao == "3":
            subprocess.run([sys.executable, "financeiro.py"])

        elif opcao == "4":
            print("Programa encerrado. Até mais!")
            break

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    menu_principal()