PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS categoria (
    id_categoria INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    descricao TEXT NOT NULL,
    tipo TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS mes (
    id_mes INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    ano TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS cartao (
    id_cartao INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    vencimento_fatura INTEGER NOT NULL,
    ultimos_digitos TEXT NOT NULL,
    validade TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS compra (
    id_compra INTEGER PRIMARY KEY AUTOINCREMENT,
    id_categoria INTEGER NOT NULL,
    id_cartao INTEGER NOT NULL,
    descricao TEXT NOT NULL,
    valor NUMERIC(10,2) NOT NULL,
    parcelamento INTEGER NOT NULL,
    situacao BOOLEAN NOT NULL,
    FOREIGN KEY (id_cartao) REFERENCES cartao (id_cartao),
    FOREIGN KEY (id_categoria) REFERENCES categoria (id_categoria)
);

CREATE TABLE IF NOT EXISTS parcela (
    id_parcela INTEGER PRIMARY KEY AUTOINCREMENT,
    id_compra INTEGER NOT NULL,
    id_mes INTEGER NOT NULL,
    situacao BOOLEAN NOT NULL,
    valor_parcela NUMERIC(10,2) NOT NULL,
    n_parcela INTEGER NOT NULL,
    FOREIGN KEY (id_compra) REFERENCES compra (id_compra),
    FOREIGN KEY (id_mes) REFERENCES mes (id_mes)
);

CREATE TABLE IF NOT EXISTS despesa_fixa (
    id_despesa INTEGER PRIMARY KEY AUTOINCREMENT,
    id_mes INTEGER NOT NULL,
    id_categoria INTEGER NOT NULL,
    descricao TEXT NOT NULL,
    dt_inicio TEXT NOT NULL,
    valor NUMERIC(10,2) NOT NULL,
    FOREIGN KEY (id_mes) REFERENCES mes (id_mes),
    FOREIGN KEY (id_categoria) REFERENCES categoria (id_categoria)
);