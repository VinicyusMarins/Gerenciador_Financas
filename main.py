from services.handleDatabase import *
from services.validation import *
from interface import *
from services.util import *

initDatabase()
historico = ["home"]

TELAS = {
    "home": home,
    "menuCadastrar": menuCadastrar,
    "cartao": MenuCadastroCartao,
    "compra": menuCadastroCompra,
    "despesa_fixa": menuCadastroDespesa
}

def rodarApp():
    while True:
        limpar()
        tela_atual = historico[-1]
        
        acao = TELAS[tela_atual]() 

        if acao == "encerrar":
            break
        elif acao == "voltar":
            historico.pop(-1)
        elif acao == "inicio" or acao == None:
            historico.clear()
            historico.append("home")
        else:
            historico.append(acao)

if __name__ == "__main__":
    rodarApp()