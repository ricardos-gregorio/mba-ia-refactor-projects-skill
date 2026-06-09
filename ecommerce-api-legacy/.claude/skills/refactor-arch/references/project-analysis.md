# Heurísticas de Análise de Projeto

## Detecção de linguagem

| Sinal | Linguagem |
|-------|-----------|
| `*.py`, `requirements.txt`, `Pipfile` | Python |
| `*.js`, `*.ts`, `package.json` | JavaScript/TypeScript |
| `*.go`, `go.mod` | Go |
| `*.rb`, `Gemfile` | Ruby |

## Detecção de framework

### Python
- `from flask import` ou `Flask(` → **Flask**
- `from fastapi import` → **FastAPI**
- `from django` → **Django**

### Node.js
- `require('express')` ou `import express` → **Express**
- `require('fastify')` → **Fastify**
- `require('@nestjs/core')` → **NestJS**

## Detecção de banco de dados

| Sinal | Banco |
|-------|-------|
| `sqlite3`, `sqlite:///`, `.db` | SQLite |
| `pg`, `postgres`, `psycopg2` | PostgreSQL |
| `mysql`, `pymysql` | MySQL |
| `mongodb`, `mongoose` | MongoDB |
| `CREATE TABLE` em migrations ou init | Inferir tabelas |
| `sqlalchemy`, `db.Model` | ORM (verificar URI) |

## Mapeamento de arquitetura

Classifique a organização atual:

| Padrão | Sinais |
|--------|--------|
| **Monolítica flat** | 1-5 arquivos na raiz, sem pastas de camada |
| **Parcialmente organizada** | Pastas `models/`, `routes/`, `services/` mas lógica misturada |
| **MVC parcial** | Controllers existem mas contêm SQL ou rotas inline |
| **God Class** | 1 classe/arquivo > 200 LOC com DB + rotas + lógica |

## Inferência de domínio

Analise nomes de rotas, tabelas, modelos e variáveis:

- `/produtos`, `/pedidos`, `produtos` → E-commerce
- `/tasks`, `/users`, `Task` → Task Manager
- `/courses`, `/checkout`, `enrollments` → LMS / E-learning
- `/auth`, `/login` → Autenticação (domínio secundário)

## Contagem de arquivos

Conte apenas arquivos-fonte da aplicação:
- Python: `*.py` exceto `__init__.py` vazios e testes
- JS: `*.js` em `src/` ou raiz, exceto config de build

## Stack por projeto conhecido (validação)

Use como sanity check, não como default cego:

| Projeto | Stack esperada |
|---------|----------------|
| code-smells-project | Python + Flask + SQLite |
| ecommerce-api-legacy | Node.js + Express + SQLite |
| task-manager-api | Python + Flask + SQLAlchemy/SQLite |
