def valid_input(s:str, tipo:type, negativo_vazio:bool): #Função geral de validação de input
# s = Texto do input, tipo = tipo para validação, negativo_vazio = valores negativos e str vazia permitido
    while True:
        entrada = input(s)
        if tipo is int or tipo is float:
            try:
                result = tipo(entrada.replace(",", "."))
                if result <= 0 and negativo_vazio == False:
                    print("[ERRO] Insira um valor positivo")
                else:
                    break
            except ValueError:
                print("[ERRO] Insira um valor valido")
        elif tipo is str: # validação de string
            if not entrada.strip() and negativo_vazio == False:
                print("[ERRO] Campo obrigatorio vazio")
            else:
                result = entrada
                break
    return result

def select_opc(inicio: int, fim: int):
    while True:
        opc = input("Insira uma opção > ")
        try:
            if not opc.strip():
                print("[ERRO] Campo vazio")
            else:
                opc = int(opc)
                if inicio <= opc <= fim:
                    return opc
                else:
                    print("[ERRO] Insira uma opção valida")
        except TypeError:
            print("[ERRO] valor inserido invalido")