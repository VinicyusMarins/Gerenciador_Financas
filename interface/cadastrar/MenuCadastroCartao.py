from services.util import menu, pausar
from services.handleCreate import cadastrarCartao

titulo = "Cadastrar Cartão"
descrição = """
Cadastre os cartões de credito que o sistema utilizará para
armazenas as informações de compras realizadas
"""

def MenuCadastroCartao():
    menu(titulo, descrição)

    cadastrarCartao()
    pausar()

    return "inicio"