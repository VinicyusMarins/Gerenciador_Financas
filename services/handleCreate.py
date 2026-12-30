from services.__init__ import execSQL, valid_input, pausar

def sql_path(nome_arquivo:str):
    return f"./schemas/cadastros/{nome_arquivo}.sql"

def cadastrarCartao():
    dadosCartao = {
        "nome": "",
        "vencimento_fatura": "",
        "ultimos_digitos": "",
        "validade": ""
    }

    for chave, valor in dadosCartao.items():
        dadosCartao[chave] = valid_input(f"Insira o {chave} > ", str, False)

    execSQL(sql_path("createCartao"), dadosCartao)

def cadastrarCompra():
    dadosCompra ={
        "descricao":str(),
        "valor":float(),
        "parcelamento":int(),
        "situacao": bool(),
        "id_cartao": int(), #FK
        "id_categoria":int(), #FK
    }

    for chave, valor in dadosCompra.items():
        if chave == "situacao":
            dadosCompra[chave] = False
        else:
            dadosCompra[chave] = valid_input(f"Insira o(a) {chave} > ", type(valor), False)

    if dadosCompra["parcelamento"] == 1:
        execSQL(sql_path("createCompra"), dadosCompra)
    else:
        dadosParcela = {
            "id_compra": int(),
            "id_mes": int(),
            "situacao": bool(),
            "valor_parcela": float(),
            "n_parcela": int()
        }

        parcelas = []

        #calculo da parcela
        valor_parcela = dadosCompra["valor"] / dadosCompra["parcelamento"]
        resto = dadosCompra["valor"] - (valor_parcela * dadosCompra["parcelamento"])

        print(f"{resto} - {valor_parcela}\nPrimeira parcela: {valor_parcela+resto}")

        # remover pausar()
        print("[INFO] parcelamento das compras em desenvolvimento]")
        pausar()

def cadastrarDespesa():
    dadosDespesa = {
        "id_despesa": int(),
        "id_mes": int(),
        "id_categoria": int(),
        "descricao": str(),
        "dt_inicio": str(),
        "valor": float()
    }

    for chave, valor in dadosDespesa.items():
        dadosDespesa[chave] = valid_input(f"Insira o(a) {chave} > ", type(valor), False)

    execSQL(sql_path("createDespesa"), dadosDespesa)
