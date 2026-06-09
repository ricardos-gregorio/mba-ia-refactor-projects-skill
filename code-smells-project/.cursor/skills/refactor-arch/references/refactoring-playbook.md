# Playbook de Refatoração

8+ padrões de transformação com exemplos antes/depois.

---

## 1. SQL Injection → Parameterized Queries

**Anti-pattern:** SQL Injection (CRITICAL)

**Antes (Python):**
```python
cursor.execute("SELECT * FROM produtos WHERE id = " + str(id))
cursor.execute(
    "INSERT INTO produtos (nome, preco) VALUES ('" + nome + "', " + str(preco) + ")"
)
```

**Depois:**
```python
cursor.execute("SELECT * FROM produtos WHERE id = ?", (id,))
cursor.execute(
    "INSERT INTO produtos (nome, preco) VALUES (?, ?)",
    (nome, preco)
)
```

**Antes (Node):**
```javascript
db.get("SELECT * FROM users WHERE email = '" + email + "'", callback);
```

**Depois:**
```javascript
db.get("SELECT * FROM users WHERE email = ?", [email], callback);
```

---

## 2. Hardcoded Secrets → Config Module + Env Vars

**Anti-pattern:** Hardcoded Credentials (CRITICAL)

**Antes:**
```python
app.config["SECRET_KEY"] = "minha-chave-super-secreta-123"
```

**Depois:**
```python
# config/settings.py
import os
SECRET_KEY = os.environ.get("SECRET_KEY", "dev-fallback")

# app.py
from config.settings import SECRET_KEY
app.config["SECRET_KEY"] = SECRET_KEY
```

---

## 3. God Class → Split by Domain

**Anti-pattern:** God Class (CRITICAL)

**Antes:** `models.py` com 300+ linhas (produtos + usuarios + pedidos)

**Depois:**
```
models/
├── produto_model.py   # get_todos_produtos, criar_produto, ...
├── usuario_model.py   # login, criar_usuario, ...
└── pedido_model.py    # criar_pedido, get_pedidos_usuario, ...
```

Cada arquivo: apenas funções de um domínio + imports de database.

---

## 4. God Class Routes → Controller + Route Split (Express)

**Anti-pattern:** God Class (CRITICAL) + Callback Hell (HIGH)

**Antes:** `AppManager.js` com `setupRoutes()` contendo checkout + report + delete

**Depois:**
```
controllers/checkoutController.js  # processCheckout(req, res)
controllers/reportController.js    # getFinancialReport(req, res)
routes/index.js                    # app.post('/api/checkout', checkoutController.process)
models/courseModel.js              # findActiveCourse(id)
services/paymentService.js         # processPayment(card, amount)
```

Use `async/await` ou Promises em vez de callbacks aninhados.

---

## 5. Plaintext Password → Hashing

**Anti-pattern:** Plaintext Password Storage (HIGH)

**Antes:**
```python
cursor.execute("INSERT INTO usuarios (senha) VALUES ('" + senha + "')")
# login: WHERE senha = '...'
```

**Depois:**
```python
import hashlib
def hash_password(senha):
    return hashlib.sha256(senha.encode()).hexdigest()

cursor.execute("INSERT INTO usuarios (senha) VALUES (?)", (hash_password(senha),))
```

Para projetos com SQLAlchemy existente, use `werkzeug.security.generate_password_hash`.

---

## 6. N+1 Queries → JOIN or Batch Load

**Anti-pattern:** N+1 Query Pattern (MEDIUM)

**Antes:**
```python
for row in pedidos:
    cursor.execute("SELECT * FROM itens_pedido WHERE pedido_id = " + str(row["id"]))
    for item in itens:
        cursor.execute("SELECT nome FROM produtos WHERE id = " + str(item["produto_id"]))
```

**Depois:**
```python
cursor.execute("""
    SELECT p.*, ip.quantidade, ip.preco_unitario, pr.nome as produto_nome
    FROM pedidos p
    JOIN itens_pedido ip ON ip.pedido_id = p.id
    JOIN produtos pr ON pr.id = ip.produto_id
    WHERE p.usuario_id = ?
""", (usuario_id,))
# Agrupar resultados em memória por pedido_id
```

---

## 7. Duplicated Validation → Shared Validator

**Anti-pattern:** Duplicated Validation Logic (MEDIUM)

**Antes:** `criar_produto()` e `atualizar_produto()` com 20 linhas idênticas de validação

**Depois:**
```python
# controllers/validators/produto_validator.py
def validate_produto_payload(dados):
    errors = []
    if not dados.get("nome"):
        errors.append("Nome é obrigatório")
    if dados.get("preco", 0) < 0:
        errors.append("Preço não pode ser negativo")
    return errors

# controller
errors = validate_produto_payload(dados)
if errors:
    return jsonify({"erro": errors[0]}), 400
```

---

## 8. Scattered Error Handling → Central Middleware

**Anti-pattern:** Missing Centralized Error Handling (MEDIUM)

**Antes:** 15 blocos `try/except` retornando formatos diferentes

**Depois:**
```python
# middlewares/error_handler.py
from flask import jsonify

def register_error_handlers(app):
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"erro": "Recurso não encontrado"}), 404

    @app.errorhandler(Exception)
    def internal(e):
        app.logger.exception(e)
        return jsonify({"erro": "Erro interno do servidor"}), 500
```

Controllers lançam exceções ou retornam tuplas consistentes.

---

## 9. Global Mutable State → Request-scoped / DI

**Anti-pattern:** Global Mutable State (HIGH)

**Antes:**
```python
db_connection = None
def get_db():
    global db_connection
```

**Depois:**
```python
# database.py — use Flask g or factory pattern
from flask import g

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"], check_same_thread=False)
    return g.db

@app.teardown_appcontext
def close_db(error):
    db = g.pop("db", None)
    if db:
        db.close()
```

---

## 10. Deprecated SQLAlchemy query.get → session.get

**Anti-pattern:** Deprecated API Usage (MEDIUM)

**Antes:**
```python
task = Task.query.get(task_id)
user = User.query.get(t.user_id)
```

**Depois:**
```python
from database import db
task = db.session.get(Task, task_id)
user = db.session.get(User, t.user_id)
```

---

## 11. Sensitive Health Endpoint → Sanitized Response

**Anti-pattern:** Sensitive Data Exposure (HIGH)

**Antes:**
```python
return jsonify({
    "secret_key": "minha-chave-super-secreta-123",
    "db_path": "loja.db",
    "debug": True
})
```

**Depois:**
```python
return jsonify({
    "status": "ok",
    "database": "connected",
    "counts": {"produtos": produtos, "usuarios": usuarios}
})
```

---

## 12. Magic Numbers → Named Constants

**Anti-pattern:** Magic Numbers (LOW)

**Antes:**
```python
if faturamento > 10000:
    desconto = faturamento * 0.1
elif faturamento > 5000:
    desconto = faturamento * 0.05
```

**Depois:**
```python
TIER_GOLD = 10000
TIER_SILVER = 5000
DISCOUNT_GOLD = 0.10

if faturamento > TIER_GOLD:
    desconto = faturamento * DISCOUNT_GOLD
```

---

## Ordem de refatoração recomendada

1. Criar estrutura de pastas MVC
2. Extrair config (secrets)
3. Corrigir SQL injection e credenciais (CRITICAL)
4. Separar God classes em models/controllers
5. Centralizar error handling
6. Eliminar N+1 e duplicação
7. Substituir APIs deprecated
8. Validar boot + endpoints
