from services.util import *
from interface import menu
from services.validation import select_opc

def menuCadastrar():
    menu("Cadastrar Entidades", "Selecione qual entidade deseja cadastrar.")
    print("""\t[1] Cartão
\t[2] Despesa Fixa
\t[3] Compra

\t[0] Voltar
""")
    opc = select_opc(0, 3)

    if opc == 0:
        return "voltar"
    elif opc == 1:
        return None
    elif opc == 2:
        return None
    elif opc == 3:
        return None
    