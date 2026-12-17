"""Leitura e gravação dos arquivos JSON da pasta data/."""
import json
import os

PASTA_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
SERVICOS = os.path.join(PASTA_DATA, "servicos.json")
USUARIOS = os.path.join(PASTA_DATA, "usuarios.json")


def carregar(caminho):
    if not os.path.exists(caminho):
        return []
    with open(caminho, encoding="utf-8") as f:
        return json.load(f)


def salvar(caminho, lista):
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(lista, f, ensure_ascii=False, indent=2)


def proximo_id(lista):
    return max((item["id"] for item in lista), default=0) + 1
