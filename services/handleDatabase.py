import sqlite3

banco = "./data/database.db"
create_bd = "./schemas/createDB.sql"

def execComando(cmd):
    conn = sqlite3.connect(banco)
    cursor = conn.cursor()

    cursor.exec(cmd)

    conn.commit()
    conn.close()

def execSQL(path:str, dados:dict):
    with open(path, "r", encoding="utf-8") as sql:
        comandos_sql = sql.read()

    conn = sqlite3.connect(banco)
    conn.execute(comandos_sql, dados)
    conn.commit()
    conn.close()

def initDatabase(): # verifica se o banco existe e cria caso não exista
    try:
        open(banco, "r")
    except:
        print("[ERRO] Arquivo não encontrado!")
        
        open(banco, "x")
        print("[INFO] Arquivo .db Criado!")

        createTables()
        print("[INFO] Banco de dados construidos!")

def createTables(): 
    with open(create_bd, "r", encoding="utf-8") as sql:
        comandos_sql = sql.read()

    conn = sqlite3.connect(banco)
    conn.executescript(comandos_sql)
    conn.commit()
    conn.close()

def consultTable(sql_path:str):
    conn = sqlite3.connect(banco)
    cursor = conn.cursor()

    with open(sql_path, "r", encoding="utf-8") as sql:
        cursor.execute(sql)

    return [dict(linha) for linha in cursor.fetchall()]