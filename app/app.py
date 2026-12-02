"""CRUD de controle de empréstimos de equipamentos de laboratório."""

import logging
from datetime import date

from flask import Flask, abort, jsonify, redirect, render_template, request, url_for

import db

app = Flask(__name__)
app.logger.setLevel(logging.INFO)


@app.before_request
def preparar_banco():
    if request.path != "/healthz":
        db.ensure_schema()


def dados_formulario():
    equipamento = request.form.get("equipamento", "").strip()
    responsavel = request.form.get("responsavel", "").strip()
    setor = request.form.get("setor", "").strip()
    data_devolucao = request.form.get("data_devolucao", "").strip()
    status = request.form.get("status", "Em andamento").strip()
    if not all([equipamento, responsavel, setor, data_devolucao, status]):
        abort(400, "Todos os campos são obrigatórios.")
    try:
        date.fromisoformat(data_devolucao)
    except ValueError:
        abort(400, "Informe uma data de devolução válida.")
    if status not in ["Em andamento", "Devolvido", "Atrasado"]:
        abort(400, "Status inválido.")
    return equipamento, responsavel, setor, data_devolucao, status


@app.route("/")
def index():
    return render_template("index.html", emprestimos=db.listar())


@app.route("/emprestimos", methods=["POST"])
def criar():
    db.criar(*dados_formulario())
    return redirect(url_for("index"))


@app.route("/emprestimos/<int:emprestimo_id>/editar")
def editar(emprestimo_id):
    emprestimo = db.buscar(emprestimo_id)
    if emprestimo is None:
        abort(404)
    return render_template("editar.html", emprestimo=emprestimo)


@app.route("/emprestimos/<int:emprestimo_id>", methods=["POST"])
def atualizar(emprestimo_id):
    if not db.atualizar(emprestimo_id, *dados_formulario()):
        abort(404)
    return redirect(url_for("index"))


@app.route("/emprestimos/<int:emprestimo_id>/excluir", methods=["POST"])
def excluir(emprestimo_id):
    if not db.excluir(emprestimo_id):
        abort(404)
    return redirect(url_for("index"))


@app.route("/api/emprestimos")
def api_emprestimos():
    return jsonify([
        {
            "id": e["id"],
            "equipamento": e["equipamento"],
            "responsavel": e["responsavel"],
            "setor": e["setor"],
            "data_devolucao": e["data_devolucao"].isoformat(),
            "status": e["status"],
            "criado_em": e["criado_em"].isoformat(),
        }
        for e in db.listar()
    ])


@app.route("/healthz")
def healthz():
    try:
        db.ping()
        return jsonify({"status": "ok"}), 200
    except Exception as exc:
        app.logger.warning("Health check falhou: %s", exc)
        return jsonify({"status": "erro", "detalhe": "banco indisponível"}), 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
