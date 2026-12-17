"""API do Luz Studio de Beleza - Atividade Final de Desenvolvimento Web."""
import os
from datetime import datetime

from flask import Flask, jsonify, request
from flask_cors import CORS
from werkzeug.security import check_password_hash, generate_password_hash

from dados import SERVICOS, USUARIOS, carregar, salvar, proximo_id
from middlewares import (validar_id, validar_login, validar_servico, validar_duracao,
                         validar_usuario, verificar_arquivo)

NOME_PROJETO = "Luz Studio de Beleza"
PASTA = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)
app.json.ensure_ascii = False
app.json.sort_keys = False
CORS(app)  # middleware global: cors


@app.before_request
def log_global():
    hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    print(f"[{NOME_PROJETO}] {hora} | {request.method} {request.path}", flush=True)


@app.before_request
def ler_json():
    """Middleware global: POST e PUT precisam enviar um objeto JSON."""
    if request.method in ("POST", "PUT"):
        if not isinstance(request.get_json(silent=True), dict):
            return jsonify(erro="Envie um corpo JSON válido"), 400


@app.get("/")
@verificar_arquivo(os.path.join(PASTA, "static", "index.html"))
def inicio():
    return app.send_static_file("index.html")


@app.get("/servicos")
@verificar_arquivo(SERVICOS)
def listar():
    return jsonify(carregar(SERVICOS)), 200


@app.get("/servicos/<id>")
@validar_id
def buscar(id):
    for servico in carregar(SERVICOS):
        if servico["id"] == id:
            return jsonify(servico), 200
    return jsonify(erro="Serviço não encontrado"), 404


def montar_servico(novo_id):
    d = request.get_json()
    return {"id": novo_id, "nome": d["nome"].strip(), "preco": d["preco"],
            "duracaoMinutos": d["duracaoMinutos"],
            "categoria": d["categoria"].strip().lower(),
            "profissional": d["profissional"].strip()}


@app.post("/servicos")
@validar_servico
@validar_duracao
def cadastrar():
    servicos = carregar(SERVICOS)
    servico = montar_servico(proximo_id(servicos))
    servicos.append(servico)
    salvar(SERVICOS, servicos)
    return jsonify(servico), 201


@app.put("/servicos/<id>")
@validar_id
@validar_servico
@validar_duracao
def editar(id):
    servicos = carregar(SERVICOS)
    for i, servico in enumerate(servicos):
        if servico["id"] == id:
            servicos[i] = montar_servico(id)
            salvar(SERVICOS, servicos)
            return jsonify(servicos[i]), 200
    return jsonify(erro="Serviço não encontrado"), 404


@app.delete("/servicos/<id>")
@validar_id
def excluir(id):
    servicos = carregar(SERVICOS)
    restantes = [s for s in servicos if s["id"] != id]
    if len(restantes) == len(servicos):
        return jsonify(erro="Serviço não encontrado"), 404
    salvar(SERVICOS, restantes)
    return "", 204


@app.post("/usuarios")
@validar_usuario
def cadastrar_usuario():
    d = request.get_json()
    email = d["email"].strip().lower()
    usuarios = carregar(USUARIOS)
    if any(u["email"] == email for u in usuarios):
        return jsonify(erro="E-mail já cadastrado"), 409
    usuario = {"id": proximo_id(usuarios), "nome": d["nome"].strip(), "email": email,
               "senha": generate_password_hash(d["senha"])}
    usuarios.append(usuario)
    salvar(USUARIOS, usuarios)
    return jsonify(id=usuario["id"], nome=usuario["nome"], email=email), 201


@app.post("/login")
@validar_login
def login():
    d = request.get_json()
    email = d["email"].strip().lower()
    for u in carregar(USUARIOS):
        if u["email"] == email and check_password_hash(u["senha"], d["senha"]):
            return jsonify(mensagem="Login realizado!",
                           usuario={"id": u["id"], "nome": u["nome"], "email": email}), 200
    return jsonify(erro="E-mail ou senha incorretos"), 401


if __name__ == "__main__":
    app.run(port=5000, debug=True, threaded=False)
