# Luz Studio de Beleza

API em Python/Flask para um salão de beleza. Atividade Final de Desenvolvimento Web (UEPB, Campus V), Prof. Dr. Gabriel de Sá.

## Integrantes
- Erika Laís de Lima Santos
- Ewellyn Suellen do Nascimento
- Keyce Valéria Dantas de Oliveira
- Letícia Santos Silva
- Waldenia Faustino Melo

## Como rodar
    python -m venv venv
    venv\Scripts\activate          (Linux/Mac: source venv/bin/activate)
    pip install -r requirements.txt
    python app.py

Acesse http://localhost:5000 (front-end) ou http://localhost:5000/servicos (API).

## Rotas e middlewares
Globais em todas as rotas: CORS, log (nome do projeto, horário, método e rota) e leitura de JSON (POST/PUT).

| Rota | Middlewares | Respostas |
|---|---|---|
| GET / | verificar_arquivo | 200, 500 |
| GET /servicos | verificar_arquivo | 200, 500 |
| GET /servicos/:id | validar_id | 200, 400, 404 |
| POST /servicos | validar_servico, validar_duracao | 201, 400 |
| PUT /servicos/:id | validar_id, validar_servico, validar_duracao | 200, 400, 404 |
| DELETE /servicos/:id | validar_id | 204, 400, 404 |
| POST /usuarios | validar_usuario | 201, 400, 409 |
| POST /login | validar_login | 200, 400, 401 |

**Campos do tema:** duracaoMinutos, categoria, profissional.

**Regra de negócio (validar_duracao):** a duração vai de 15 a 240 minutos, em múltiplos de 15, para encaixar na agenda do salão.

As senhas são salvas como hash em data/usuarios.json.

## Testes (Thunder Client / Postman, Body > JSON)
Salve cada captura na pasta prints/.

1. POST /usuarios (201). As integrantes já estão cadastradas (senha de teste: 123456). Para o print, apague a última (Waldenia) de data/usuarios.json, junto com a vírgula anterior, e cadastre de novo:
   `{"nome": "Waldenia Faustino Melo", "email": "waldenia.faustino@aluno.uepb.edu.br", "senha": "123456"}`
2. POST /login com os mesmos email e senha (200)
3. POST /login com senha errada (401)
4. GET /servicos e GET /servicos/1 (200)
5. GET /servicos/abc (400)
6. POST /servicos (201):
   `{"nome": "Escova", "preco": 45, "duracaoMinutos": 45, "categoria": "cabelo", "profissional": "Marina"}`
7. Mesmo corpo com "duracaoMinutos": 20 (400, middleware do tema)
8. PUT /servicos/1 com o corpo do item 6 (200)
9. DELETE /servicos/2 (204)
10. Terminal mostrando o log com o nome do projeto
