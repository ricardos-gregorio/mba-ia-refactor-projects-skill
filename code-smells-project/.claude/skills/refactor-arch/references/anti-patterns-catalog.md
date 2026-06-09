# Catálogo de Anti-Patterns

Cada entrada: **nome**, **severidade**, **sinais de detecção**, **impacto**.

---

## CRITICAL

### 1. SQL Injection (String Concatenation)
**Sinais:** Queries SQL montadas com `+`, f-strings ou template literals interpolando input do usuário.
```python
cursor.execute("SELECT * FROM users WHERE id = " + str(id))
cursor.execute(f"SELECT * FROM produtos WHERE nome = '{nome}'")
```
```javascript
db.run("SELECT * FROM users WHERE email = '" + email + "'")
```
**Impacto:** Execução arbitrária de SQL; comprometimento total do banco.

### 2. Hardcoded Credentials / Secrets
**Sinais:** `SECRET_KEY`, `password`, `api_key`, `paymentGatewayKey`, tokens em código-fonte.
**Impacto:** Exposição de credenciais em repositório e logs.

### 3. Arbitrary SQL Execution Endpoint
**Sinais:** Endpoint que executa SQL recebido no body (`/admin/query`, `executar_query`).
**Impacto:** Backdoor total no banco de dados.

### 4. God Class / God File
**Sinais:** Arquivo/classe > 200 LOC combinando DB, rotas, validação e formatação (ex: `AppManager.js`, `models.py` monolítico).
**Impacto:** Impossível testar ou evoluir módulos isoladamente.

---

## HIGH

### 5. Business Logic in Routes/Controllers
**Sinais:** Controllers com queries SQL diretas, cálculos de negócio complexos, loops de notificação.
**Impacto:** Viola SRP; dificulta testes unitários.

### 6. Plaintext Password Storage
**Sinais:** Senha salva/comparada sem hash (`senha = dados['senha']`, `pass TEXT` sem bcrypt).
**Impacto:** Vazamento de credenciais se DB for comprometido.

### 7. Global Mutable State
**Sinais:** `global db_connection`, `globalCache = {}`, variáveis module-level mutáveis compartilhadas.
**Impacto:** Race conditions, estado imprevisível entre requests.

### 8. Callback Hell / Deep Nesting in Routes
**Sinais:** 4+ níveis de callbacks aninhados dentro de handlers Express.
**Impacto:** Código ilegível; erros silenciosos; difícil manutenção.

### 9. Sensitive Data Exposure in Responses
**Sinais:** Retorno de `senha`, `secret_key`, `db_path` em endpoints de health/debug.
**Impacto:** Vazamento de informações sensíveis.

---

## MEDIUM

### 10. N+1 Query Pattern
**Sinais:** Loop sobre lista principal com query individual por item (pedidos → itens → produtos).
**Impacto:** Degradação de performance com volume.

### 11. Duplicated Validation Logic
**Sinais:** Mesmas regras de validação copiadas em create/update (ex: validação de produto repetida).
**Impacto:** Inconsistência quando regras mudam.

### 12. Missing Centralized Error Handling
**Sinais:** `try/except` repetido em cada handler retornando formatos diferentes; sem middleware de erro.
**Impacto:** Respostas inconsistentes; bugs difíceis de rastrear.

### 13. Side Effects via print() in Production Code
**Sinais:** `print("ENVIANDO EMAIL")`, `console.log` de dados sensíveis (cartão, chaves).
**Impacto:** Logs poluídos; possível vazamento em produção.

### 14. Deprecated API Usage
**Sinais:**
- Flask: `@app.before_first_request` (removido Flask 2.3+)
- SQLAlchemy: `Model.query.get(id)` → preferir `db.session.get(Model, id)` (2.0 style)
- Node: `new Buffer()` → `Buffer.from()`
- Express: `app.del()` → `app.delete()`
**Impacto:** Quebra em upgrades de dependências.

---

## LOW

### 15. Magic Numbers / Strings
**Sinais:** Literais numéricos ou strings de status/categoria sem constante nomeada (`0.1`, `'pendente'`, `10000`).
**Impacto:** Dificulta leitura e manutenção.

### 16. Poor Variable Naming
**Sinais:** Variáveis de 1-2 chars em handlers (`u`, `e`, `p`, `cid`, `cc`).
**Impacto:** Reduz legibilidade.

### 17. Unused Imports
**Sinais:** `import os, sys, json` declarados mas não usados no arquivo.
**Impacto:** Ruído visual; possível confusão.

### 18. Bare except / Silent Failures
**Sinais:** `except:` sem tipo, `except Exception` engolindo erro sem log.
**Impacto:** Bugs ocultos difíceis de diagnosticar.

---

## Checklist de varredura

Para cada arquivo-fonte, verifique:
1. Queries SQL — parametrizadas ou concatenadas?
2. Secrets — hardcoded ou em config/env?
3. Tamanho/responsabilidades — God file?
4. Handlers — lógica de negócio ou apenas orquestração?
5. Loops com queries internas — N+1?
6. Respostas — expõem dados sensíveis?
7. Estado global — mutável?
8. APIs deprecated — imports/métodos obsoletos?
