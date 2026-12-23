from services.util import *
from interface import menu
from services.validation import select_opc

def menuCadastrar():
    menu("Cadastrar Entidades", "Selecione qual entidade deseja cadastrar.")
    print("""\t[1] Cartão
\t[2] Despesa Fixa
\t[3] Compra
\t[4] Voltar
""")
    opc = select_opc(1, 4)
    