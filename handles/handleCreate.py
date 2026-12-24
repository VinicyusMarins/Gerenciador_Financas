from handles.handleDB import execSQL
from services.validation import valid_input

sql_path = "./schemas/createCartao.sql"

def cadastrarCartao():
    dados = {
        "nome": "",
        "ultimos_digitos": "",
        "validade": ""
    }

    for chave, valor in dados.items():
        dados[chave] = valid_input(f"Insira o {chave} > ", str, False)

    print(dados)

    execSQL(sql_path, dados)