"""Acesso ao PostgreSQL gerenciado na Aiven."""

import os
from contextlib import contextmanager

import psycopg2
from psycopg2.extras import RealDictCursor

_schema_ready = False


@contextmanager
def get_connection():
    url = os.environ.get("AIVEN_DB_URL")
    if not url:
        raise RuntimeError("AIVEN_DB_URL não configurada")

    conn = psycopg2.connect(
        url,
        cursor_factory=RealDictCursor,
        connect_timeout=10
    )

    try:
        with conn:
            yield conn
    finally:
        conn.close()


def ensure_schema():
    global _schema_ready
    if _schema_ready:
        return
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS emprestimos (
                    id SERIAL PRIMARY KEY,
                    equipamento TEXT NOT NULL,
                    responsavel TEXT NOT NULL,
                    setor TEXT NOT NULL,
                    data_devolucao DATE NOT NULL,
                    status TEXT NOT NULL DEFAULT 'Em andamento',
                    criado_em TIMESTAMPTZ NOT NULL DEFAULT now()
                );
            """)
    _schema_ready = True


def listar():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, equipamento, responsavel, setor, data_devolucao,
                       status, criado_em
                FROM emprestimos ORDER BY id DESC;
            """)
            return cur.fetchall()


def buscar(emprestimo_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, equipamento, responsavel, setor, data_devolucao,
                       status, criado_em
                FROM emprestimos WHERE id = %s;
            """, (emprestimo_id,))
            return cur.fetchone()


def criar(equipamento, responsavel, setor, data_devolucao, status):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO emprestimos
                    (equipamento, responsavel, setor, data_devolucao, status)
                VALUES (%s, %s, %s, %s, %s) RETURNING id;
            """, (equipamento, responsavel, setor, data_devolucao, status))
            return cur.fetchone()["id"]


def atualizar(emprestimo_id, equipamento, responsavel, setor, data_devolucao, status):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE emprestimos
                SET equipamento = %s, responsavel = %s, setor = %s,
                    data_devolucao = %s, status = %s
                WHERE id = %s;
            """, (equipamento, responsavel, setor, data_devolucao, status, emprestimo_id))
            return cur.rowcount > 0


def excluir(emprestimo_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM emprestimos WHERE id = %s;", (emprestimo_id,))
            return cur.rowcount > 0


def ping():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT 1;")
