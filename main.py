from handles.handleDB import *
from services.validation import *
from interface import home
from services.util import *

initDatabase()
historico = ["home"]

TELAS = {
    "home": home
}

def rodarApp():
    while True:
        limpar()
        tela_atual = historico[-1]
        
        acao = TELAS[tela_atual]() 

        if acao == "encerrar":
            break
        elif acao == "voltar"
        else:
            historico.append(acao)

if __name__ == "__main__":
    rodarApp()