
"""
CRUD de vagas de estágio usando apenas SQL e o módulo sqlite3

C - Create -> INSERT
R - Read -> SELECT
U - Update -> UPDATE
D - Delete -> DELETE
"""

import sqlite3
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARQUIVO_BANCO = RAIZ / 'vagas.db'
ARQUIVO_SCHEMA = RAIZ / 'sql' / 'schema.sql'


def conectar(caminho=ARQUIVO_BANCO):
    conexao = sqlite3.connect(caminho)
    conexao.row_factory = sqlite3.Row
    return conexao


def criar_tabela(conexao):
    conexao.executescript(ARQUIVO_SCHEMA.read_text(encoding='utf-8'))


def criar_vaga(conexao, titulo, empresa, telefone):
    sql = 'INSERT INTO vaga (titulo, empresa, telefone) VALUES (?, ?, ?)'
    cursor = conexao.execute(sql, (titulo.upper(), empresa, telefone))
    conexao.commit()
    return cursor.lastrowid


def listar_vagas(conexao):
    sql = 'SELECT id, titulo, empresa, telefone FROM vaga ORDER BY id'
    return conexao.execute(sql).fetchall()


def buscar_vaga(conexao, id):
    sql = 'SELECT id, titulo, empresa, telefone FROM vaga WHERE id = ?'
    return conexao.execute(sql, (id,)).fetchone()


def atualizar_vaga(conexao, id, titulo, empresa, telefone):
    sql = 'UPDATE vaga SET titulo = ?, empresa = ?, telefone = ? WHERE id = ?'
    cursor = conexao.execute(sql, (titulo.upper(), empresa, telefone, id))
    conexao.commit()
    return cursor.rowcount


def remover_vaga(conexao, id):
    sql = 'DELETE FROM vaga WHERE id = ?'
    cursor = conexao.execute(sql, (id,))
    conexao.commit()
    return cursor.rowcount
