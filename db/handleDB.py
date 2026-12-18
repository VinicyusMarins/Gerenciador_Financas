import sqlite3
import os

def initDatabase(): # verifica se o banco existe e cria caso não exista
    try:
        open("./data/database.db")
    except:
        print("[ERRO] Arquivo não encontrado!")
        os.system("mkdir data")
        
        open("./data/database.db", "x")
        print("[INFO] Arquivo .db Criado!")

        createTables()
        #print("[INFO] Banco de dados construidos!")

def createTables(): 
    pass

# initDatabase()