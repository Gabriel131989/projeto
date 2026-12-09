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

def calcular_total(gastos):
    total = 0
    for gasto in gastos:
        total = total + gasto[2]

    print("Total de gastos: R$", total)


def consultar_orcamento(gastos):
    orcamento = float(input("Digite o orçamento inicial da viagem: R$ "))

    total = 0

    for gasto in gastos:
        total = total + gasto[2]

    disponivel = orcamento - total

    print("Orçamento inicial: R$", orcamento)
    print("Total gasto: R$", total)
    print("Orçamento disponível: R$", disponivel)

    if disponivel < 0:
        print("Você ultrapassou o orçamento!")
    else:
        print("Você ainda tem dinheiro disponível!")


def salvar_dados(hospedagens, gastos):
    arquivo = open("hospedagens.csv", "w")
    
    for hospedagem in hospedagens:
        arquivo.write(str(hospedagem) + "\n")

    arquivo.close()

    arquivo = open("gastos.csv", "w")

    for gasto in gastos:
        arquivo.write(str(gasto) + "\n")

    arquivo.close()

    print("Dados salvos com sucesso!")

hospedagens = []
gastos = []

cadastrar_hospedagem(hospedagens)
registrar_gasto(gastos)
calcular_total(gastos)
consultar_orcamento(gastos)
salvar_dados(hospedagens,gastos)