================================
ARCHITECTURE AUDIT REPORT
================================
Project: task-manager-api
Stack:   Python + Flask + SQLAlchemy
Files:   12 analyzed | ~900 lines of code

## Summary
CRITICAL: 0 | HIGH: 3 | MEDIUM: 4 | LOW: 2

## Findings

### [HIGH] Hardcoded SECRET_KEY
File: app.py:13
Description: SECRET_KEY hardcoded como 'super-secret-key-123' no app factory.
Impact: Credencial exposta em repositório; impossível configurar por ambiente.
Recommendation: Extrair para config/settings.py com os.environ.get().

### [HIGH] Hardcoded SMTP Credentials
File: services/notification_service.py:9-10
Description: email_user e email_password hardcoded no NotificationService.
Impact: Credenciais de email expostas no código-fonte.
Recommendation: Carregar de config/settings.py via variáveis de ambiente.

### [HIGH] Password Hash Exposure in API
File: models/user.py:16-25
Description: User.to_dict() inclui campo password (hash MD5) em todas as respostas.
Impact: Vazamento de hash de senha para clientes da API.
Recommendation: Excluir password do to_dict() padrão; expor apenas com flag explícita.

### [MEDIUM] Deprecated SQLAlchemy query.get()
File: routes/task_routes.py:67,117,158,188,195,227
Description: Uso de Task.query.get() e User.query.get() — deprecated no SQLAlchemy 2.0.
Impact: Quebra em upgrade de dependências.
Recommendation: Substituir por db.session.get(Model, id).

### [MEDIUM] N+1 Query in Task Listing
File: routes/task_routes.py:14-57
Description: Loop em Task.query.all() com User.query.get e Category.query.get por task.
Impact: Performance degrada linearmente com número de tasks.
Recommendation: Usar joinedload ou query com JOIN.

### [MEDIUM] Business Logic in Routes
File: routes/task_routes.py:86-154, routes/report_routes.py:12-101
Description: Rotas contêm validação extensa, cálculos de overdue e montagem de relatórios.
Impact: Viola SRP; dificulta testes unitários dos handlers HTTP.
Recommendation: Extrair para controllers/ ou services/ dedicados.

### [MEDIUM] Weak Password Hashing (MD5)
File: models/user.py:28-32
Description: set_password usa hashlib.md5 — algoritmo fraco e deprecated para senhas.
Impact: Hashes vulneráveis a rainbow tables.
Recommendation: Migrar para werkzeug.security.generate_password_hash (pbkdf2/bcrypt).

### [LOW] Unused Imports
File: app.py:7, routes/task_routes.py:7
Description: import os, sys, json declarados mas não utilizados.
Impact: Ruído visual no código.
Recommendation: Remover imports não usados.

### [LOW] Bare except Clauses
File: routes/task_routes.py:62, routes/user_routes.py:130
Description: except: sem tipo captura KeyboardInterrupt e oculta erros.
Impact: Bugs difíceis de diagnosticar.
Recommendation: Capturar Exception específica e logar.

================================
Total: 9 findings
================================
