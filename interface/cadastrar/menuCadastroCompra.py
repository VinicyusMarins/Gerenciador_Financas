from services import menu, pausar, cadastrarCompra

titulo = "Cadastrar Compra"
descricao = """
Cadastre no sistemas as compras realizadas
"""

def menuCadastroCompra():
    menu(titulo, descricao)

    cadastrarCompra()

    return "inicio"