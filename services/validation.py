def valid_input(s:str, tipo:type, negativo:bool):
    while True:
        entrada = input(s)

        if tipo is int or tipo is float:
            try:
                result = tipo(entrada.replace(",", "."))
                if result < 0 and negativo == False:
                    print("[ERRO] Insira um valor positivo")
                else:
                    break
            except ValueError:
                print("[ERRO] Insira um valor inteiro valido")
        
        elif tipo is str: # validação de string
            if not entrada.strip():
                print("[ERRO] Campo obrigatorio vazio")
            else:
                result = entrada
                break

    return result
