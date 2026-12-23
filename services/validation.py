def valid_input(s:str, tipo:type, negativo_vazio:bool): #Função geral de validação de input
# s = Texto do input, tipo = tipo para validação, negativo_vazio = valores negativos e str vazia permitido
    while True:
        entrada = input(s)
        if tipo is int or tipo is float:
            try:
                result = tipo(entrada.replace(",", "."))
                if result < 0 and negativo_vazio == False:
                    print("[ERRO] Insira um valor positivo")
                else:
                    break
            except ValueError:
                print("[ERRO] Insira um valor inteiro valido")
        elif tipo is str: # validação de string
            if not entrada.strip() and negativo_vazio == False:
                print("[ERRO] Campo obrigatorio vazio")
            else:
                result = entrada
                break
    return result