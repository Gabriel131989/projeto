import subprocess
import sys
import os
import projeto.style as style

pasta = os.path.dirname(os.path.abspath(__file__))


def menu_principal():
    while True:
        style.mostrar_menu()

        opcao = input("Escolha uma opção: ").strip().lstrip("0")

        if opcao == "1":
            subprocess.run([sys.executable, "gerenciamento.py"], cwd=pasta)

        elif opcao == "2":
            subprocess.run([sys.executable, "guia.py"], cwd=pasta)

        elif opcao == "3":
            subprocess.run([sys.executable, "financeiro.py"], cwd=pasta)

        elif opcao == "4":
            style.mostrar_sucesso("Programa encerrado. Até mais!")
            break

        else:
            style.mostrar_erro("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    menu_principal()