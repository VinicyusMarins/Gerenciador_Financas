from services import menu, select_opc, pausar

titulo = "Menu Visualizar"
descricao = "Visualize os dados salvos no sistema"

def menuVisualizar():
    menu(titulo, descricao)
    print("""\t[1] Compras
\t[2] Parcelas do Mês
\t[3] Cartões

\t[0] Voltar
""")
    opc = select_opc(0, 3)

    if opc == 0:
        return "voltar"
    elif opc == 1:
        return "ver_compras"
    elif opc == 2:
        return "ver_parcelas_mes"
    elif opc == 3:
        return "ver_cartoes"