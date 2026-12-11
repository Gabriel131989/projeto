import lib
import os
import style

viagens = []
ARQUIVO = "viagens.csv"


def menu_principal():
    while True:
        style.console.rule("[bold cyan]GERENCIAMENTO DE VIAGENS")

        style.console.print("1 - Cadastrar viagem", style="cyan")
        style.console.print("2 - Consultar viagens", style="cyan")
        style.console.print("3 - Editar viagem", style="cyan")
        style.console.print("4 - Excluir viagem", style="cyan")
        style.console.print("5 - Salvar viagens", style="cyan")
        style.console.print("6 - Recuperar viagens", style="cyan")
        style.console.print("7 - Sair", style="red")

        style.divisoria()

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_viagem()
        elif opcao == "2":
            consultar_viagens()
        elif opcao == "3":
            editar_viagem()
        elif opcao == "4":
            excluir_viagem()
        elif opcao == "5":
            salvar_viagens()
        elif opcao == "6":
            recuperar_viagens()
        elif opcao == "7":
            print("Programa encerrado. Até mais!")
            break
        else:
            print("Opção inválida! Tente novamente.")


def cadastrar_viagem():
    print("\nCADASTRAR VIAGEM")

    destino = input("Digite o destino da viagem: ").strip()

    if destino == "":
        print("O destino não pode ficar vazio!")
        return

    data_ida = input("Digite a data de ida: ").strip()
    data_volta = input("Digite a data de volta: ").strip()

    if data_ida == "" or data_volta == "":
        print("As datas não podem ficar vazias!")
        return

    if viagens:
        novo_id = max(viagem["id"] for viagem in viagens) + 1
    else:
        novo_id = 1

    viagem = {
        "id": novo_id,
        "destino": destino,
        "data_ida": data_ida,
        "data_volta": data_volta
    }

    viagens.append(viagem)
    salvar_viagens()

    print("\nViagem cadastrada com sucesso!")


def consultar_viagens():
    print("\nVIAGENS CADASTRADAS")

    if len(viagens) == 0:
        print("Nenhuma viagem cadastrada.")
        return

    for viagem in viagens:
        print("-----------------------------------------")
        print("Código:", viagem["id"])
        print("Destino:", viagem["destino"])
        print("Data de ida:", viagem["data_ida"])
        print("Data de volta:", viagem["data_volta"])

    print("-----------------------------------------")


def editar_viagem():
    print("\n========== EDITAR VIAGEM ==========")

    if len(viagens) == 0:
        print("Não existem viagens para editar.")
        return

    consultar_viagens()

    try:
        codigo = int(input("\nDigite o código da viagem que deseja editar: "))
    except ValueError:
        print("Digite um código válido!")
        return

    for viagem in viagens:
        if viagem["id"] == codigo:

            print("\nDeixe vazio o campo que não deseja alterar.")

            novo_destino = input("Novo destino: ").strip()
            nova_ida = input("Nova data de ida: ").strip()
            nova_volta = input("Nova data de volta: ").strip()

            if novo_destino != "":
                viagem["destino"] = novo_destino

            if nova_ida != "":
                viagem["data_ida"] = nova_ida

            if nova_volta != "":
                viagem["data_volta"] = nova_volta

            salvar_viagens()
            print("\nViagem atualizada com sucesso!")
            return

    print("Viagem não encontrada!")


def excluir_viagem():
    print("\n========== EXCLUIR VIAGEM ==========")

    if len(viagens) == 0:
        print("Não existem viagens para excluir.")
        return

    consultar_viagens()

    try:
        codigo = int(input("\nDigite o código da viagem que deseja excluir: "))
    except ValueError:
        print("Digite um código válido!")
        return

    for viagem in viagens:
        if viagem["id"] == codigo:
            viagens.remove(viagem)
            salvar_viagens()
            print("\nViagem excluída com sucesso!")
            return

    print("Viagem não encontrada!")


def salvar_viagens():
    dados = []

    for viagem in viagens:
        dados.append([
            viagem["id"],
            viagem["destino"],
            viagem["data_ida"],
            viagem["data_volta"]
        ])

    try:
        lib.salvar_dados(ARQUIVO, dados)
        print("\nViagens salvas com sucesso!")

    except OSError:
        print("Erro ao salvar as viagens!")


def recuperar_viagens():
    global viagens

    print("\n========== RECUPERAR VIAGENS ==========")

    caminho = os.path.join(os.path.dirname(__file__), ARQUIVO)

    if not os.path.exists(caminho):
        print("Nenhum arquivo de viagens encontrado.")
        return

    try:
        dados = lib.carregar_dados(ARQUIVO)
        registros = []

        for dado in dados:
            viagem = {
                "id": int(dado[0]),
                "destino": dado[1],
                "data_ida": dado[2],
                "data_volta": dado[3]
            }

            registros.append(viagem)

        viagens = registros
        print("Viagens recuperadas com sucesso!")

    except (OSError, ValueError, IndexError):
        print("Não foi possível recuperar as viagens.")


if __name__ == "__main__":
    recuperar_viagens()
    menu_principal()