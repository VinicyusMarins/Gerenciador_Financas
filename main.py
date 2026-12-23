from handles.handleDB import *
from services.validation import *
from interface import home

initDatabase()

while True:
    home()
    opc = valid_input("Insira uma opção > ", int, False)
    # Adicionar limitador do input para 1 a 5
    break