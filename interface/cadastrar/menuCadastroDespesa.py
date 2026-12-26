from services import menu, cadastrarDespesa, pausar

titulo = "Cadastrar Despesa fixa"
descricao = """
Cadastre as despesas fixas dos meses 
"""

def menuCadastroDespesa():
    menu(titulo, descricao)

    cadastrarDespesa()
    pausar() # após adicionar a lógica remova

    return "inicio"