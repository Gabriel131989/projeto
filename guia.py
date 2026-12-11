import lib
atracoes = lib.carregar_dados("atracoes.csv")
def cadastrar_atracao():
    nome = input("Digite o nome da atração: ")
    descricao = input("Digite a descrição da atração: ")
    localizacao = input("Digite a localização: ")
    horario = input("Digite o horário de funcionamento: ")
    categoria = input("Digite a categoria da atraçâo: ")
    preco = input("Digite o preço da atraçâo: ")

    atracao = [nome,descricao,localizacao,horario,categoria,preco]
    atracoes.append(atracao)
    lib.salvar_dados("atracoes.csv", atracoes)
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

def editar_atracao():
    nome_pesquisa = input("Digite o nome da atração que deseja editar:")
    for atracao in atracoes:
        if atracao[0].lower() == nome_pesquisa.lower():
             atracao[0] = input("Novo nome: ")
             atracao[1] = input("Nova descrição: ")
             atracao[2] = input("Nova localização: ")
             atracao[3] = input("Novo horário: ")
             atracao[4] = input("Nova categoria: ")
             atracao[5] = input("Novo preço: ")

             lib.salvar_dados("atracoes.csv", atracoes)
             print("Atração atualizada com sucesso!")
        return

        print("Atração não encontrada.")

def excluir_atracao():
    nome = input("Digite o nome da atração que deseja excluir: ")

    for atracao in atracoes:
        if atracao[0].lower() == nome.lower():
            atracoes.remove(atracao)
            lib.salvar_dados("atracoes.csv", atracoes)
            print("Atração excluída com sucesso!")
            return

    print("Atração não encontrada.")

listar_atracoes()



