from services.util import *
from services.validation import select_opc

def menuCadastrar():
    menu("Cadastrar Entidades", "Selecione qual entidade deseja cadastrar.")
    print("""\t[1] Compra
\t[2] Despesa Fixa
\t[3] Cartão

\t[0] Voltar
""")
    opc = select_opc(0, 3)

    if opc == 0:
        return "voltar"
    elif opc == 1:
        return "compra"
    elif opc == 2:
        return "despesa_fixa"
    elif opc == 3:
        return "cartao"
    