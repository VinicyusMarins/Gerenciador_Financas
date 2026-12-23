import os

def limpar():
    os.system("clear")

def pausar():
    while True:
        continuar = input("\nDigite [ENTER] para continuar > ")
        if continuar.strip() == "" or continuar != "":
            break

pausar()