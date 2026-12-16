import csv
import style
import lib
atracoes = lib.carregar_dados("atracoes.csv")

def cadastrar_atracao():
    nome = input("Digite o nome da atração: ")
    descricao = input("Digite a descrição da atração: ")
    localizacao = input("Digite a localização: ")
    horario = input("Digite o horário de funcionamento: ")
    categoria = input("Digite a categoria da atração: ")
    preco = input("Digite o preço da atração: ")

    atracao = [nome, descricao, localizacao, horario, categoria, preco]

    atracoes.append(atracao)
    lib.salvar_dados("atracoes.csv", atracoes)

    print("Atração cadastrada com sucesso!")


def listar_atracoes():
    if len(atracoes) == 0:
        print("Nenhuma atração cadastrada.")
    else:
        for atracao in atracoes:
            print("\nNome:", atracao[0])
            print("Descrição:", atracao[1])
            print("Localização:", atracao[2])
            print("Horário:", atracao[3])
            print("Categoria:", atracao[4])
            print("Preço:", atracao[5])


def pesquisar_atracao():
    nome = input("Digite o nome da atração: ")
    encontrada = False

    for atracao in atracoes:
        if atracao[0].lower() == nome.lower():
            print("Nome:", atracao[0])
            print("Descrição:", atracao[1])
            print("Localização:", atracao[2])
            print("Horário:", atracao[3])
            print("Categoria:", atracao[4])
            print("Preço:", atracao[5])
            encontrada = True
            break

    if not encontrada:
        print("Atração não encontrada!")


def filtrar_por_categoria():
    categoria = input("Digite a categoria: ")
    encontrada = False

    for atracao in atracoes:
        if atracao[4].lower() == categoria.lower():
            print("Nome:", atracao[0])
            print("Localização:", atracao[2])
            print("Preço:", atracao[5])
            encontrada = True

    if not encontrada:
        print("Nenhuma atração encontrada nessa categoria.")


def consultar_preco():
    nome = input("Digite o nome da atração: ")
    encontrada = False

    for atracao in atracoes:
        if atracao[0].lower() == nome.lower():
            print("Preço:", atracao[5])
            encontrada = True
            break

    if not encontrada:
        print("Atração não encontrada!")


def editar_atracao():
    nome = input("Digite o nome da atração que deseja editar: ")

    for atracao in atracoes:
        if atracao[0].lower() == nome.lower():
            atracao[0] = input("Novo nome: ")
            atracao[1] = input("Nova descrição: ")
            atracao[2] = input("Nova localização: ")
            atracao[3] = input("Novo horário: ")
            atracao[4] = input("Nova categoria: ")
            atracao[5] = input("Novo preço: ")

            lib.salvar_dados("atracoes.csv", atracoes)

            print("Atração atualizada com sucesso!")
            return

    print("Atração não encontrada!")


def excluir_atracao():
    nome = input("Digite o nome da atração que deseja excluir: ")

    for atracao in atracoes:
        if atracao[0].lower() == nome.lower():
            atracoes.remove(atracao)
            lib.salvar_dados("atracoes.csv", atracoes)

            print("Atração excluída com sucesso!")
            return

    print("Atração não encontrada!")


def main():
    while True:
        style.console.rule("[bold cyan]GUIA TURÍSTICO")

        style.console.print("1 - Cadastrar atração", style="cyan")
        style.console.print("2 - Listar atrações", style="cyan")
        style.console.print("3 - Pesquisar atração", style="cyan")
        style.console.print("4 - Filtrar por categoria", style="cyan")
        style.console.print("5 - Consultar preço", style="cyan")
        style.console.print("6 - Editar atração", style="cyan")
        style.console.print("7 - Excluir atração", style="cyan")
        style.console.print("0 - Voltar", style="red")

        style.divisoria()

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
            editar_atracao()
        elif opcao == "7":
            excluir_atracao()
        elif opcao == "0":
            break
        else:
            print("Opção inválida!")


if __name__ == "__main__":
    main()



