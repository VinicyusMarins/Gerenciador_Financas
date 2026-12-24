import os

def limpar():
    os.system("clear")

def pausar():
    while True:
        continuar = input("\nDigite [ENTER] para continuar > ")
        if continuar.strip() == "" or continuar != "":
            break

def menu(titulo: str, descrição: str):
    length = 80
    centro = int((length - len(titulo))/2)
    if not descrição.strip():
        print(f"{"="*length}\n{" "*centro}{titulo}\n{"="*length}")
    else:
        print(f"""{"="*length}
{" "*centro}{titulo}
{"-"*length}
{descrição}
{"="*length}
""")
