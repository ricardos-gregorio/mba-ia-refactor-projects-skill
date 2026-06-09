================================
ARCHITECTURE AUDIT REPORT
================================
Project: ecommerce-api-legacy
Stack:   Node.js + Express
Files:   3 analyzed | ~140 lines of code

## Summary
CRITICAL: 2 | HIGH: 4 | MEDIUM: 2 | LOW: 2

## Findings

### [CRITICAL] God Class — AppManager.js
File: src/AppManager.js:4-141
Description: Classe única contém init DB, seed, registro de rotas, checkout, relatório financeiro e delete de usuários.
Impact: Impossível testar módulos isoladamente; violação total de SRP.
Recommendation: Separar em models/, controllers/, routes/ e services/.

### [CRITICAL] Hardcoded Credentials
File: src/utils.js:1-7
Description: dbPass, paymentGatewayKey e smtpUser hardcoded no código-fonte.
Impact: Exposição de credenciais de produção em repositório.
Recommendation: Mover para config/settings.js com process.env.

### [HIGH] Callback Hell in Routes
File: src/AppManager.js:28-128
Description: Handlers com 4-5 níveis de callbacks aninhados (db.get → db.run → db.run → db.run).
Impact: Código ilegível; erros silenciosos; manutenção impossível.
Recommendation: Promisificar SQLite e usar async/await nos controllers.

### [HIGH] Global Mutable State
File: src/utils.js:9-10
Description: globalCache e totalRevenue como variáveis module-level mutáveis.
Impact: Estado compartilhado imprevisível entre requests.
Recommendation: Remover ou isolar em serviço com escopo controlado.

### [HIGH] Weak Password Hashing
File: src/utils.js:17-23
Description: badCrypto() usa loop de 10000 concatenações base64 — não é hash criptográfico.
Impact: Senhas facilmente reversíveis ou colidíveis.
Recommendation: Usar crypto.createHash('sha256') ou bcrypt.

### [HIGH] Sensitive Data in Logs
File: src/AppManager.js:45
Description: console.log imprime número do cartão e chave do gateway de pagamento.
Impact: Vazamento de PCI/sensitive data em logs.
Recommendation: Remover logs de dados sensíveis; usar paymentService abstrato.

### [MEDIUM] N+1 Query in Financial Report
File: src/AppManager.js:89-125
Description: forEach aninhado com db.get/db.all por curso, matrícula e pagamento.
Impact: Performance degrada com escala; race condition no array report.
Recommendation: Queries sequenciais com async/await ou JOINs.

### [MEDIUM] Missing Centralized Error Handling
File: src/AppManager.js:28-137
Description: Cada callback retorna res.status(500).send() com formatos diferentes (string vs json).
Impact: Respostas inconsistentes para clientes.
Recommendation: Middleware errorHandler centralizado.

### [LOW] Poor Variable Naming
File: src/AppManager.js:29-33
Description: Variáveis de 1-2 chars: u, e, p, cid, cc no handler de checkout.
Impact: Reduz legibilidade e manutenibilidade.
Recommendation: Renomear para userName, email, password, courseId, cardNumber.

### [LOW] Orphan Records on User Delete
File: src/AppManager.js:131-137
Description: DELETE de usuário não remove enrollments/payments; mensagem admite dados "sujos".
Impact: Integridade referencial comprometida.
Recommendation: Cascade delete ou soft delete documentado.

================================
Total: 10 findings
================================
