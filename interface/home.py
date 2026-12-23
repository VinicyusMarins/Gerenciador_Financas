from interface.menu import menu

def home():
    menu("Gerenciador Financeiro", "")
    print(f"""\t[1] Cadastrar
\t[2] Visualizar
\t[3] Editar
\t[4] Excluir
\t[5] Encerrar
""")