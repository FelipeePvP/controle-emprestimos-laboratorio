"""Testes de integração do CRUD; o Actions fornece um PostgreSQL temporário."""

import os
import sys
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

pytestmark = pytest.mark.skipif(
    not os.environ.get("AIVEN_DB_URL"), reason="AIVEN_DB_URL não definida"
)


@pytest.fixture()
def client():
    import app as app_module
    import db

    db.ensure_schema()
    with db.get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("TRUNCATE emprestimos RESTART IDENTITY;")
    app_module.app.config["TESTING"] = True
    return app_module.app.test_client()


def formulario(**sobrescritos):
    dados = {
        "equipamento": "Notebook Dell",
        "responsavel": "Ana Silva",
        "setor": "Laboratório de Informática",
        "data_devolucao": "2026-12-10",
        "status": "Em andamento",
    }
    dados.update(sobrescritos)
    return dados


def test_healthz_ok(client):
    resp = client.get("/healthz")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"


def test_crud_completo(client):
    resp = client.post("/emprestimos", data=formulario())
    assert resp.status_code == 302

    dados = client.get("/api/emprestimos").get_json()
    assert len(dados) == 1
    assert dados[0]["equipamento"] == "Notebook Dell"
    assert dados[0]["responsavel"] == "Ana Silva"
    assert dados[0]["setor"] == "Laboratório de Informática"
    assert dados[0]["data_devolucao"] == "2026-12-10"
    assert dados[0]["status"] == "Em andamento"

    emprestimo_id = dados[0]["id"]
    assert client.get("/").status_code == 200
    assert client.get(f"/emprestimos/{emprestimo_id}/editar").status_code == 200

    resp = client.post(
        f"/emprestimos/{emprestimo_id}",
        data=formulario(equipamento="Projetor", status="Devolvido"),
    )
    assert resp.status_code == 302
    dados = client.get("/api/emprestimos").get_json()
    assert dados[0]["equipamento"] == "Projetor"
    assert dados[0]["status"] == "Devolvido"

    resp = client.post(f"/emprestimos/{emprestimo_id}/excluir")
    assert resp.status_code == 302
    assert client.get("/api/emprestimos").get_json() == []


def test_campos_obrigatorios(client):
    resp = client.post("/emprestimos", data=formulario(equipamento=" "))
    assert resp.status_code == 400


def test_data_invalida(client):
    resp = client.post("/emprestimos", data=formulario(data_devolucao="data-invalida"))
    assert resp.status_code == 400


def test_status_invalido(client):
    resp = client.post("/emprestimos", data=formulario(status="Desconhecido"))
    assert resp.status_code == 400


def test_emprestimo_inexistente(client):
    assert client.get("/emprestimos/9999/editar").status_code == 404
    assert client.post("/emprestimos/9999/excluir").status_code == 404


def test_healthz_sem_banco(client, monkeypatch):
    monkeypatch.setenv("AIVEN_DB_URL", "postgres://x:y@127.0.0.1:1/nada")
    resp = client.get("/healthz")
    assert resp.status_code == 503
