from rich.console import Console

console = Console()


def mostrar_menu():
    console.rule("[bold cyan]ORGANIZADOR DE VIAGENS")

    console.print("\n1 - Gerenciar viagens", style="cyan")
    console.print("2 - Guia turístico", style="cyan")
    console.print("3 - Hospedagem e finanças", style="cyan")
    console.print("4 - Sair", style="red")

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