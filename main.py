from handles.handleDB import *
from services.validation import *
from interface import home
from services.util import *

initDatabase()

while True:
    limpar()
    home()
    opc = select_opc(1, 5)
    
    match(opc):
        case 1:
            pass
        case 2:
            pass
        case 3:
            pass
        case 4:
            pass
        case 5:
            limpar()
            print("[INFO] Programa Encerrado!")
            break