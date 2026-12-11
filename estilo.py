from rich.console import Console

console = Console()

def mostrar_menu():
    console.rule("[bold cyan]ORGANIZADOR DE VIAGENS")

    console.print("\nVIAGENS", style="bold cyan")
    print(" 01 | Cadastrar viagem")
    print(" 02 | Consultar viagens")
    print(" 03 | Editar viagem")

    console.print("\nGUIA TURÍSTICO", style="bold cyan")
    print(" 04 | Cadastrar atração")
    print(" 05 | Listar atrações")
    print(" 06 | Pesquisar atração")
    print(" 07 | Filtrar por categoria")
    print(" 08 | Consultar preço")

    console.print("\nFINANCEIRO", style="bold cyan")
    print(" 09 | Cadastrar hospedagem")
    print(" 10 | Registrar gasto")
    print(" 11 | Calcular total")
    print(" 12 | Consultar orçamento")
    print(" 13 | Salvar dados")

    console.print("\n 14 | Sair", style="red")
    divisoria()

def mostrar_sucesso(mensagem):
    console.print(mensagem, style="green")

def mostrar_erro(mensagem):
    console.print(mensagem, style="red")

def mostrar_aviso(mensagem):
    console.print(mensagem, style="yellow")

def ler_entrada(pergunta):
    return input(pergunta)

def divisoria():
    console.rule(style="cyan")