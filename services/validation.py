def valid_int(str:str):
    while True:
        entrada = input(str)

        try:
            result = int(entrada)
            if result < 0:
                print("[ERRO] Insira um valor positivo")
            else:
                break
        except ValueError:
            print("[ERRO] Insira um valor inteiro valido")

    return result
