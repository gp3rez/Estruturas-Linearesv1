"""Persistência em SQLite. Nenhuma consulta usa ORDER BY: a ordenação é feita na aplicação."""
import json
import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path

CAMINHO_DB = Path(__file__).parent / "clinica.db"


def _conectar():
    conexao = sqlite3.connect(CAMINHO_DB)
    conexao.row_factory = sqlite3.Row
    return conexao


def _executar(sql, params=()):
    with closing(_conectar()) as c:
        cursor = c.execute(sql, params)
        c.commit()
        return cursor.lastrowid


def _consultar(sql, params=()):
    with closing(_conectar()) as c:
        return [dict(linha) for linha in c.execute(sql, params).fetchall()]


def iniciar():
    with closing(_conectar()) as c:
        c.executescript("""
            CREATE TABLE IF NOT EXISTS pacientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                servico TEXT NOT NULL,
                nome TEXT NOT NULL,
                prioridade INTEGER NOT NULL,
                observacao TEXT NOT NULL,
                dados TEXT NOT NULL,
                medico TEXT,
                status TEXT NOT NULL DEFAULT 'aguardando',
                criado_em TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS acoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                servico TEXT NOT NULL,
                tipo TEXT NOT NULL,
                paciente_id INTEGER NOT NULL,
                descricao TEXT NOT NULL
            );
        """)
        c.commit()


def _paciente(linha):
    linha["dados"] = json.loads(linha["dados"])
    return linha


def inserir_paciente(servico, nome, prioridade, observacao, dados):
    return _executar(
        "INSERT INTO pacientes (servico, nome, prioridade, observacao, dados, criado_em) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (servico, nome, prioridade, observacao, json.dumps(dados, ensure_ascii=False),
         datetime.now().strftime("%d/%m/%Y %H:%M")),
    )


def listar_pacientes(servico, status=None):
    sql = "SELECT * FROM pacientes WHERE servico = ?"
    params = [servico]
    if status:
        sql += " AND status = ?"
        params.append(status)
    return [_paciente(l) for l in _consultar(sql, params)]


def atualizar_status(paciente_id, status):
    _executar("UPDATE pacientes SET status = ? WHERE id = ?", (status, paciente_id))


def atualizar_medico(paciente_id, medico):
    _executar("UPDATE pacientes SET medico = ? WHERE id = ?", (medico, paciente_id))


def remover_paciente(paciente_id):
    _executar("DELETE FROM pacientes WHERE id = ?", (paciente_id,))


# ---- histórico de ações (alimenta a Pilha) ----
def registrar_acao(servico, tipo, paciente_id, descricao):
    _executar("INSERT INTO acoes (servico, tipo, paciente_id, descricao) VALUES (?, ?, ?, ?)",
              (servico, tipo, paciente_id, descricao))


def listar_acoes(servico):
    return _consultar("SELECT * FROM acoes WHERE servico = ?", (servico,))


def remover_acao(acao_id):
    _executar("DELETE FROM acoes WHERE id = ?", (acao_id,))
