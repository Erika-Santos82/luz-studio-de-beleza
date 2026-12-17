"""Middlewares específicos das rotas (decorators do Flask)."""
import math
import os
import re
from functools import wraps

from flask import jsonify, request

CATEGORIAS = ["cabelo", "unhas", "estetica", "maquiagem", "sobrancelhas"]


def erro(mensagem, status=400):
    return jsonify(erro=mensagem), status


def texto(valor):
    return isinstance(valor, str) and valor.strip() != ""


def verificar_arquivo(caminho):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if not os.path.exists(caminho):
                return erro("Arquivo não encontrado no servidor", 500)
            return f(*args, **kwargs)
        return wrapper
    return decorator


def validar_id(f):
    @wraps(f)
    def wrapper(id):
        if not re.fullmatch(r"[0-9]+", id):
            return erro("O ID deve ser numérico")
        return f(int(id))
    return wrapper


def validar_servico(f):
    """Validação padrão dos campos obrigatórios."""
    @wraps(f)
    def wrapper(*args, **kwargs):
        d = request.get_json()
        if not texto(d.get("nome")):
            return erro("O nome é obrigatório")
        preco = d.get("preco")
        if type(preco) not in (int, float) or not math.isfinite(preco) or preco <= 0:
            return erro("O preço deve ser um número maior que zero")
        if not texto(d.get("profissional")):
            return erro("O profissional é obrigatório")
        categoria = d.get("categoria")
        if not texto(categoria) or categoria.strip().lower() not in CATEGORIAS:
            return erro("Categoria inválida. Use: " + ", ".join(CATEGORIAS))
        return f(*args, **kwargs)
    return wrapper


def validar_duracao(f):
    """Regra de negócio do salão: atendimento de 15 a 240 min, em blocos de 15."""
    @wraps(f)
    def wrapper(*args, **kwargs):
        duracao = request.get_json().get("duracaoMinutos")
        if type(duracao) is not int or not 15 <= duracao <= 240 or duracao % 15 != 0:
            return erro("duracaoMinutos deve ser de 15 a 240, em múltiplos de 15")
        return f(*args, **kwargs)
    return wrapper


def validar_usuario(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        d = request.get_json()
        if not all(texto(d.get(c)) for c in ("nome", "email", "senha")):
            return erro("nome, email e senha são obrigatórios")
        if "@" not in d["email"]:
            return erro("E-mail inválido: falta o @")
        return f(*args, **kwargs)
    return wrapper


def validar_login(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        d = request.get_json()
        if not (texto(d.get("email")) and texto(d.get("senha"))):
            return erro("email e senha são obrigatórios")
        return f(*args, **kwargs)
    return wrapper
