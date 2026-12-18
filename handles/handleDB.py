import sqlite3
import os

banco = "./data/database.db"

def execDB(cmd):
    conn = sqlite3.connect(banco)
    cursor = conn.cursor()

    cursor.exec(cmd)

    conn.commit()
    conn.close()

def initDatabase(): # verifica se o banco existe e cria caso não exista
    try:
        open(banco)
    except:
        print("[ERRO] Arquivo não encontrado!")
        os.system("mkdir data")
        
        open(banco, "x")
        print("[INFO] Arquivo .db Criado!")

        createTables()
        #print("[INFO] Banco de dados construidos!")

def createTables(): 
    pass

# initDatabase()