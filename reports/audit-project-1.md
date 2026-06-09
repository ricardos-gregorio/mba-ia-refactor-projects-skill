================================
ARCHITECTURE AUDIT REPORT
================================
Project: code-smells-project
Stack:   Python + Flask
Files:   4 analyzed | ~800 lines of code

## Summary
CRITICAL: 4 | HIGH: 3 | MEDIUM: 3 | LOW: 2

## Findings

### [CRITICAL] SQL Injection (String Concatenation)
File: models.py:28-29, 47-50, 109-111, 289-299
Description: Queries SQL montadas com concatenação de strings interpolando IDs, emails e termos de busca do usuário.
Impact: Execução arbitrária de SQL; comprometimento total do banco de dados.
Recommendation: Usar queries parametrizadas com placeholders `?`.

### [CRITICAL] Hardcoded Credentials
File: app.py:7-8
Description: SECRET_KEY hardcoded como 'minha-chave-super-secreta-123' no código-fonte.
Impact: Exposição de credencial em repositório e logs; impossível rotacionar em produção.
Recommendation: Extrair para config/settings.py com os.environ.get().

### [CRITICAL] Arbitrary SQL Execution Endpoint
File: app.py:59-78
Description: Endpoint POST /admin/query executa SQL arbitrário recebido no body da requisição.
Impact: Backdoor total no banco de dados sem autenticação.
Recommendation: Remover endpoint ou restringir a ambiente de desenvolvimento com auth.

### [CRITICAL] God File — Monolithic models.py
File: models.py:1-315
Description: Arquivo único contém toda lógica de persistência para produtos, usuários e pedidos com formatação inline.
Impact: Impossível testar domínios em isolamento; qualquer mudança afeta todo o sistema.
Recommendation: Separar em models/produto_model.py, usuario_model.py, pedido_model.py.

### [HIGH] Sensitive Data Exposure in Health Endpoint
File: controllers.py:287-289
Description: health_check retorna secret_key, db_path e debug=True na resposta JSON.
Impact: Vazamento de informações sensíveis para qualquer cliente.
Recommendation: Retornar apenas status, database connected e counts agregados.

### [HIGH] Plaintext Password Storage
File: models.py:109-111, 126-129
Description: Senhas armazenadas e comparadas em texto plano no banco SQLite.
Impact: Comprometimento total de credenciais se DB vazar.
Recommendation: Aplicar hashing (werkzeug.security ou hashlib) antes de persistir.

### [HIGH] Global Mutable Database Connection
File: database.py:4-9
Description: Variável global db_connection compartilhada entre todas as requisições.
Impact: Estado imprevisível em ambientes multi-thread; dificulta testes.
Recommendation: Usar Flask g + teardown_appcontext para conexão request-scoped.

### [MEDIUM] N+1 Query Pattern
File: models.py:171-233
Description: Loops aninhados executam query separada para itens_pedido e produtos por cada pedido.
Impact: Degradação quadrática de performance com volume de pedidos.
Recommendation: Usar JOIN único e agrupar resultados em memória.

### [MEDIUM] Duplicated Validation Logic
File: controllers.py:24-62, 64-96
Description: Validação idêntica de produto duplicada em criar_produto e atualizar_produto.
Impact: Regras inconsistentes quando uma cópia é atualizada e a outra não.
Recommendation: Extrair validate_produto_payload() compartilhado.

### [MEDIUM] Missing Centralized Error Handling
File: controllers.py:1-292
Description: 15+ blocos try/except repetidos retornando formatos ligeiramente diferentes.
Impact: Respostas inconsistentes; erros não logados centralmente.
Recommendation: Middleware error_handler com @app.errorhandler(Exception).

### [LOW] Magic Numbers in Sales Report
File: models.py:257-262
Description: Thresholds 10000, 5000, 1000 e percentuais 0.1, 0.05, 0.02 sem constantes nomeadas.
Impact: Dificulta manutenção e compreensão das regras de desconto.
Recommendation: Extrair para config/settings.py como TIER_GOLD, DISCOUNT_GOLD, etc.

### [LOW] Debug print() Statements
File: controllers.py:8, 57, 208-210; app.py:56
Description: print() espalhados simulando notificações e debug em handlers de produção.
Impact: Logs não estruturados; poluição de stdout em produção.
Recommendation: Usar app.logger ou serviço de notificação dedicado.

================================
Total: 12 findings
================================
