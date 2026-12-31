from services import menu,ver_cartoes, pausar

titulo = "Cartões cadastrados"
descricao = ""

def menuVerCartoes():
    menu(titulo, descricao)
    #adicionar função ver cartoes do handleConsult
    ver_cartoes()
    pausar()

    return "inicio"