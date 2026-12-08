
viagens = []


def menu_principal():
    while True:
        print("\n========== ORGANIZADOR DE VIAGENS ==========")
        print("1 - Cadastrar viagem")
        print("2 - Consultar viagens")
        print("3 - Editar viagem")
        print("4 - Sair")
        print("============================================")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_viagem()
        elif opcao == "2":
            consultar_viagens()
        elif opcao == "3":
            editar_viagem()
        elif opcao == "4":
            print("Programa encerrado. Até mais!")
            break
        else:
            print("Opção inválida! Tente novamente.")


def cadastrar_viagem():
    print("\n========== CADASTRAR VIAGEM ==========")

    destino = input("Digite o destino da viagem: ").strip()

    if destino == "":
        print("O destino não pode ficar vazio!")
        return

    data_ida = input("Digite a data de ida: ").strip()
    data_volta = input("Digite a data de volta: ").strip()

    if data_ida == "" or data_volta == "":
        print("As datas não podem ficar vazias!")
        return

    viagem = {
        "id": len(viagens) + 1,
        "destino": destino,
        "data_ida": data_ida,
        "data_volta": data_volta
    }

    viagens.append(viagem)

    print("\nViagem cadastrada com sucesso!")


def consultar_viagens():
    print("\n========== VIAGENS CADASTRADAS ==========")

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

            novo_destino = input(
                "Novo destino: "
            ).strip()

            nova_ida = input(
                "Nova data de ida: "
            ).strip()

            nova_volta = input(
                "Nova data de volta: "
            ).strip()

            if novo_destino != "":
                viagem["destino"] = novo_destino

            if nova_ida != "":
                viagem["data_ida"] = nova_ida

            if nova_volta != "":
                viagem["data_volta"] = nova_volta

            print("\nViagem atualizada com sucesso!")
            return

    print("Viagem não encontrada!")


menu_principal()
