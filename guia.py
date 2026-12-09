atracoes = []
def cadastrar_atracao():
    nome = input("Digite o nome da atração: ")
    descricao = input("Digite a descrição da atração: ")
    localizacao = input("Digite a localização: ")
    horario = input("Digite o horário de funcionamento: ")
    categoria = input("Digite a categoria da atraçâo: ")
    preco = input("Digite o preço da atraçâo: ")

    atracao = [nome,descricao,localizacao,horario,categoria,preco]
    atracoes.append(atracao)
    print("Atração cadastrada com sucesso!")
    return atracoes

def listar_atracoes():
    if len(atracoes) == 0:
        print("Nenhuma atraçâo cadastrada.")
    else:
        print("----------------")
        for atracao in atracoes:
            print("nome", atracao[0])
            print("Descriçâo:", atracao[1])
            print("Localizaçâo:", atracao[2])
            print("Horário de funcionamento:", atracao[3])
            print("Categoria:", atracao[4])
            print("preço:", atracao[5])
def pesquisar_atracao():
    nome_pesquisa = input("Digite o nome da atração que deseja pesquisar:")
    encontrada = False
    for atracao in atracoes:
        if atracao[0].lower() == nome_pesquisa.lower():
            print("Atração encontrada:")
            print("nome", atracao[0])
            print("Descriçâo:", atracao[1])
            print("Localizaçâo:", atracao[2])
            print("Horário de funcionamento:", atracao[3])
            print("Categoria:", atracao[4])
            print("preço:", atracao[5])
            encontrada = True
            break
    if not encontrada:
        print("Atração não encontrada.")

def filtrar_por_categoria():
    categoria = input("Digite a categoria que deseja filtrar:")
    encontrou = False

    for atracao in atracoes:
        if atracao[4].lower() == categoria.lower():
            print("Atração:", atracao[0])
            print("Localização:", atracao[2])
            print("Preço:", atracao[5])
            encontrou = True

    if encontrou == False:
        print("Nenhuma atração encontrada nessa categoria.")


def consultar_preco():
    nome_pesquisa = input("Digite o nome da atração: ")
    encontrou = False

    for atracao in atracoes:
        if atracao[0].lower() == nome_pesquisa.lower():
            print("Preço da atração:", atracao[5])
            encontrou = True
            break

    if encontrou == False:
        print("Atração não encontrada.")

while True:
    print("\n===== GUIA TURÍSTICO =====")
    print("1 - Cadastrar atração")
    print("2 - Listar atrações")
    print("3 - Pesquisar atração")
    print("4 - Filtrar por categoria")
    print("5 - Consultar preço")
    print("6 - Sair")

    opcao = input("Escolha uma opção: ")


    if opcao == "1":
        cadastrar_atracao()
    elif opcao == "2":
        listar_atracoes()
    elif opcao == "3":
        pesquisar_atracao()
    elif opcao == "4":
        filtrar_por_categoria()
    elif opcao == "5":
        consultar_preco()
    elif opcao == "6":
        print("Encerrando o programa...")
        break
    else:
        print("Opção inválida!")
