from services import menu, pausar

titulo = "Menu Visualizar"
descricao = "Visualize os dados salvos no sistema"

def menuVisualizar():
    menu(titulo, descricao)
    print("""[1] Compras
    [2] Parcelas do Mês
    [3] cartões

    [0] Voltar
""")
    pausar()

    return "inicio" # remover quando adicionar a logica