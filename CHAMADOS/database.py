import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
CAMINHO_BANCO = BASE_DIR / "empresa.db"


def conexao():
    conexao = sqlite3.connect(CAMINHO_BANCO)

    conexao.execute("""
        PRAGMA foreign_keys = ON
    """)

    return conexao

def executar(codigo):
    conexa = conexao()
    cursor = conexa.cursor()

    cursor.execute(codigo)

    conexa.commit()
    conexa.close()

def criar_tabelas():
    #USUARIOS
    executar("""
             CREATE TABLE IF NOT EXISTS usuarios
             (id INTEGER PRIMARY KEY AUTOINCREMENT,
             nome TEXT NOT NULL,
             email TEXT NOT NULL UNIQUE,
             senha TEXT NOT NULL,
             atividade TEXT NOT NULL DEFAULT 'ativo')
             """)
    
    #TECNICOS
    executar("""
             CREATE TABLE IF NOT EXISTS tecnicos
             (id INTEGER PRIMARY KEY AUTOINCREMENT,
             nome TEXT NOT NULL,
             email TEXT NOT NULL UNIQUE,
             senha TEXT NOT NULL,
             salario FLOAT NOT NULL,
             cargo TEXT NOT NULL,
             atividade TEXT NOT NULL DEFAULT 'ativo')
             """)
    
    #CHAMADOS
    executar("""
             CREATE TABLE IF NOT EXISTS chamados
             (id INTEGER PRIMARY KEY AUTOINCREMENT,
             titulo TEXT NOT NULL,
             descricao TEXT NOT NULL,
             status TEXT NOT NULL DEFAULT 'aberto',
             prioridade TEXT NOT NULL,
             id_usuario INTEGER NOT NULL,
             id_tecnico INTEGER,

             FOREIGN KEY (id_usuario)
                REFERENCES usuarios(id),
             
             FOREIGN KEY (id_tecnico)
                REFERENCES tecnicos(id)
             )""")