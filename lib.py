import csv
from pathlib import Path

pasta = Path(__file__).resolve().parent


def salvar_dados(nome_arquivo, dados):
    caminho = pasta / nome_arquivo

    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerows(dados)

def carregar_dados(nome_arquivo):
    caminho = pasta / nome_arquivo

    try:
        with open(caminho, "r", newline="", encoding="utf-8") as arquivo:
            leitor = csv.reader(arquivo)
            return list(leitor)

    except FileNotFoundError:
        return []


def adicionar_item(dados, item):
    dados.append(item)


def listar_itens(dados):
    if not dados:
        print("Nenhum registro cadastrado.")
    else:
        for i in range(len(dados)):
            print(i + 1, ":", dados[i])


def buscar_item(dados, nome):
    for item in dados:
        if item[0].lower().strip() == nome.lower().strip():
            return item

    return None


def editar_item(dados):
    listar_itens(dados)

    nome = input("Digite o nome do registro que deseja alterar: ")
    item = buscar_item(dados, nome)

    if item is not None:
        novo_nome = input("Digite o novo nome: ")
        item[0] = novo_nome
        print("Registro alterado com sucesso!")
    else:
        print("Registro não encontrado!")


def remover_item(dados):
    nome = input("Digite o nome do registro que deseja excluir: ")
    item = buscar_item(dados, nome)

    if item is not None:
        dados.remove(item)
        print("Registro excluído com sucesso!")
    else:
        print("Registro não encontrado!")