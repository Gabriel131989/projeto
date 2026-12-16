import csv
import lib
import style

def cadastrar_hospedagem(hospedagens):
    nome = input("Digite o nome do hotel:")
    endereco = input("Digite o endereço do hotel: ")
    diaria = float(input("Digite o valor da diária:"))
    quantidade_dias = int(input("Digite a quantidade de dias: "))
    total = diaria * quantidade_dias
    hospedagem = [nome, endereco, diaria, quantidade_dias, total]
    hospedagens.append(hospedagem)

    print("Hospedagem cadastrada com sucesso")
    print("Hotel:", nome)
    print("Endereço:", endereco)
    print("Valor total: R$", total)

def registrar_gasto(gastos):
    descricao = input("Digite a descrição do gasto: ")
    categoria = input("Digite a categoria: ")
    valor = float(input("Digite o valor do gasto: R$ "))

    gasto = [descricao, categoria, valor]
    gastos.append(gasto)

    print("Gasto registrado com sucesso")
    print("Descrição:", descricao)
    print("Categoria:", categoria)
    print("Valor: R$", valor)


def calcular_total(hospedagens, gastos):
    total = 0

    for hospedagem in hospedagens:
        total = total + hospedagem[4]

    for gasto in gastos:
        total = total + gasto[2]

    print("Total de gastos: R$", total)
    return total


def consultar_orcamento(total):
    orcamento = float(input("Digite o orçamento inicial da viagem: R$ "))

    disponivel = orcamento - total

    print("Orçamento inicial: R$", orcamento)
    print("Total gasto: R$", total)
    print("Orçamento disponível: R$", disponivel)

    if disponivel < 0:
        print("Você ultrapassou o orçamento!")
    elif disponivel == 0:
        print("Você atingiu o limite do orçamento!")
    else:
        print("Você ainda tem dinheiro disponível!")


def salvar_dados(hospedagens, gastos):
    arquivo = open("hospedagens.csv", "w", encoding="utf-8", newline="")
    escritor = csv.writer(arquivo)

    for hospedagem in hospedagens:
        escritor.writerow(hospedagem)

    arquivo.close()

    arquivo = open("gastos.csv", "w", encoding="utf-8", newline="")
    escritor = csv.writer(arquivo)

    for gasto in gastos:
        escritor.writerow(gasto)

    arquivo.close()

    print("Dados salvos com sucesso!")


def listar_registros(hospedagens, gastos):
    print("\nHospedagens cadastradas:")

    for hospedagem in hospedagens:
        print(hospedagem)

    print("\nGastos registrados:")

    for gasto in gastos:
        print(gasto)


def editar_gasto(gastos):
    descricao = input("Digite o gasto que deseja editar: ")

    for gasto in gastos:
        if gasto[0] == descricao:
            gasto[0] = input("Nova descrição: ")
            gasto[1] = input("Nova categoria: ")
            gasto[2] = float(input("Novo valor: "))
            print("Gasto atualizado!")
            return

    print("Gasto não encontrado!")


def excluir_gasto(gastos):
    descricao = input("Digite o gasto que deseja excluir: ")

    for gasto in gastos:
        if gasto[0] == descricao:
            gastos.remove(gasto)
            print("Gasto excluído!")
            return

    print("Gasto não encontrado!")


def editar_hospedagem(hospedagens):
    nome = input("Digite o hotel que deseja editar: ")

    for hospedagem in hospedagens:
        if hospedagem[0] == nome:
            hospedagem[0] = input("Novo nome: ")
            hospedagem[1] = input("Novo endereço: ")
            hospedagem[2] = float(input("Nova diária: "))
            hospedagem[3] = int(input("Nova quantidade de dias: "))
            hospedagem[4] = hospedagem[2] * hospedagem[3]
            print("Hospedagem atualizada!")
            return

    print("Hospedagem não encontrada!")


def excluir_hospedagem(hospedagens):
    nome = input("Digite o hotel que deseja excluir: ")

    for hospedagem in hospedagens:
        if hospedagem[0] == nome:
            hospedagens.remove(hospedagem)
            print("Hospedagem excluída!")
            return

    print("Hospedagem não encontrada!")


def carregar_registros():
    hospedagens = lib.carregar_dados("hospedagens.csv")
    gastos = lib.carregar_dados("gastos.csv")

    hospedagens = [h for h in hospedagens if len(h) == 5]
    gastos = [g for g in gastos if len(g) == 3]

    for hospedagem in hospedagens:
        hospedagem[2] = float(hospedagem[2])
        hospedagem[3] = int(hospedagem[3])
        hospedagem[4] = float(hospedagem[4])

    for gasto in gastos:
        gasto[2] = float(gasto[2])

    return hospedagens, gastos

hospedagens, gastos = carregar_registros()

while True:
    style.console.rule("[bold cyan]PLANEJAMENTO FINANCEIRO")

    style.console.print("1 - Cadastrar hospedagem", style="cyan")
    style.console.print("2 - Registrar gasto", style="cyan")
    style.console.print("3 - Listar registros", style="cyan")
    style.console.print("4 - Editar hospedagem", style="cyan")
    style.console.print("5 - Excluir hospedagem", style="cyan")
    style.console.print("6 - Editar gasto", style="cyan")
    style.console.print("7 - Excluir gasto", style="cyan")
    style.console.print("8 - Calcular total", style="cyan")
    style.console.print("9 - Consultar orçamento", style="cyan")
    style.console.print("10 - Voltar", style="red")

    style.divisoria()

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_hospedagem(hospedagens)
        salvar_dados(hospedagens, gastos)
    elif opcao == "2":
        registrar_gasto(gastos)
        salvar_dados(hospedagens, gastos)
    elif opcao == "3":
        listar_registros(hospedagens, gastos)
    elif opcao == "4":
        editar_hospedagem(hospedagens)
        salvar_dados(hospedagens, gastos)
    elif opcao == "5":
        excluir_hospedagem(hospedagens)
        salvar_dados(hospedagens, gastos)
    elif opcao == "6":
        editar_gasto(gastos)
        salvar_dados(hospedagens, gastos)
    elif opcao == "7":
        excluir_gasto(gastos)
        salvar_dados(hospedagens, gastos)    
    elif opcao == "8":
        calcular_total(hospedagens, gastos)
    elif opcao == "9":
        total = calcular_total(hospedagens, gastos)
        consultar_orcamento(total)
    elif opcao == "10":
        salvar_dados(hospedagens, gastos)
        break
    else:
        print("Opção inválida")