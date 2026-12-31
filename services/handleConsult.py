from .__init__ import consultTable
from pprint import pprint

sql_path = "./schemas/consultas/consultCartao.sql"

def ver_cartoes():
    dadosConsult = consultTable(sql_path)
    pprint(dadosConsult)
