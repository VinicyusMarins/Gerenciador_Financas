from interface.menu import menu
from services.validation import select_opc

def home():
    menu("Gerenciador Financeiro", "")
    print(f"""\t[1] Cadastrar
\t[2] Visualizar
\t[3] Editar
\t[4] Excluir

\t[0] Encerrar
""")
    opc = select_opc(0, 4)
    if opc == 0:
        return "encerrar"
    elif opc == 1:
        return "menuCadastrar"
    elif opc == 2:
        return "visualizar"
    elif opc == 3:
        return "editar"
    elif opc == 4:
        return "excluir"
    