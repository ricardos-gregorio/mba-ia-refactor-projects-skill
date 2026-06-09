# mba-ia-refactor-projects-skill

Desafio MBA — Skill de Auditoria e Refatoração Arquitetural.

Fork do repositório [devfullcycle/mba-ia-refactor-projects-skill](https://github.com/devfullcycle/mba-ia-refactor-projects-skill) com skill `refactor-arch` implementada, 3 projetos refatorados e relatórios de auditoria.

**Ferramenta:** Cursor (equivalente a Custom Skills — path `.cursor/skills/refactor-arch/` e `.claude/skills/refactor-arch/`)

---

## A) Análise Manual

### Projeto 1 — `code-smells-project` (Python/Flask — E-commerce)

| Severidade | Problema | Arquivo | Justificativa |
|------------|----------|---------|---------------|
| CRITICAL | SQL Injection | `models.py` | Queries concatenadas com input do usuário permitem execução arbitrária de SQL |
| CRITICAL | Hardcoded SECRET_KEY | `app.py:7-8` | Credencial exposta no repositório |
| CRITICAL | Endpoint SQL arbitrário | `app.py:59-78` | Backdoor `/admin/query` sem autenticação |
| CRITICAL | God file models.py | `models.py` | 315 linhas com 3 domínios misturados |
| HIGH | Exposição de secret no health | `controllers.py:287-289` | API vaza secret_key e db_path |
| MEDIUM | N+1 queries | `models.py:171-233` | Loop com queries aninhadas por pedido/item |
| MEDIUM | Validação duplicada | `controllers.py` | criar/atualizar produto repetem mesmas regras |
| LOW | Magic numbers | `models.py:257-262` | Thresholds de desconto sem constantes |

### Projeto 2 — `ecommerce-api-legacy` (Node.js/Express — LMS)

| Severidade | Problema | Arquivo | Justificativa |
|------------|----------|---------|---------------|
| CRITICAL | God Class AppManager | `AppManager.js` | DB + rotas + checkout + relatório em uma classe |
| CRITICAL | Credenciais hardcoded | `utils.js:1-7` | paymentGatewayKey e senhas no código |
| HIGH | Callback hell | `AppManager.js:28-128` | 4-5 níveis de callbacks aninhados |
| HIGH | Estado global mutável | `utils.js:9-10` | globalCache compartilhado entre requests |
| HIGH | Hash fraco (badCrypto) | `utils.js:17-23` | Não é hash criptográfico real |
| MEDIUM | N+1 no relatório | `AppManager.js:89-125` | Queries aninhadas por curso/matrícula |
| LOW | Nomes de variáveis ruins | `AppManager.js:29-33` | u, e, p, cid, cc |

### Projeto 3 — `task-manager-api` (Python/Flask — Task Manager)

| Severidade | Problema | Arquivo | Justificativa |
|------------|----------|---------|---------------|
| HIGH | SECRET_KEY hardcoded | `app.py:13` | Configuração insegura |
| HIGH | Credenciais SMTP hardcoded | `notification_service.py:9-10` | Senha de email no código |
| HIGH | Password no to_dict() | `models/user.py:16-25` | Hash exposto na API |
| MEDIUM | query.get deprecated | `routes/*.py` | SQLAlchemy 2.0 deprecou |
| MEDIUM | N+1 em listagem | `routes/task_routes.py:14-57` | User/Category fetch por task |
| MEDIUM | Lógica pesada nas routes | `routes/task_routes.py` | Validação e relatórios no handler HTTP |
| LOW | Imports não usados | `app.py:7` | os, sys, json sem uso |
| LOW | bare except | `routes/task_routes.py:62` | Oculta erros |

---

## B) Construção da Skill

### Estrutura

```
.cursor/skills/refactor-arch/   # Cursor
.claude/skills/refactor-arch/   # Claude Code (entregável)
├── SKILL.md
└── references/
    ├── project-analysis.md
    ├── anti-patterns-catalog.md
    ├── report-template.md
    ├── mvc-guidelines.md
    └── refactoring-playbook.md
```

### Decisões de design

- **SKILL.md enxuto** com 3 fases sequenciais; conhecimento de domínio nos arquivos `references/` (progressive disclosure).
- **Catálogo com 18 anti-patterns** cobrindo CRITICAL → LOW + APIs deprecated (SQLAlchemy 2.0, Flask before_first_request).
- **Playbook com 12 transformações** before/after em Python e Node.js.
- **Agnosticismo:** heurísticas por sinais sintáticos (imports, padrões SQL, estrutura de pastas) — não por nome de projeto.

### Desafios

- Projetos com níveis de organização diferentes exigem Fase 3 adaptativa (monolito vs parcialmente MVC).
- Cursor usa `.cursor/skills/` em vez de `.claude/skills/` — skill duplicada em ambos os paths.

---

## C) Resultados

### Findings por projeto (Fase 2)

| Projeto | CRITICAL | HIGH | MEDIUM | LOW | Total |
|---------|----------|------|--------|-----|-------|
| code-smells-project | 4 | 3 | 3 | 2 | 12 |
| ecommerce-api-legacy | 2 | 4 | 2 | 2 | 10 |
| task-manager-api | 0 | 3 | 4 | 2 | 9 |

### Antes / Depois

**code-smells-project:** 4 arquivos flat → `config/`, `models/`, `controllers/`, `views/`, `middlewares/`

**ecommerce-api-legacy:** `AppManager.js` + `utils.js` → `config/`, `db/`, `models/`, `controllers/`, `routes/`, `services/`, `middlewares/`

**task-manager-api:** routes monolíticas → `config/`, `middlewares/`, credenciais via env, `db.session.get()` moderno

### Checklist de validação

#### Projeto 1 — code-smells-project
- [x] Fase 1: Python/Flask detectado
- [x] Fase 2: 12 findings (≥5, inclui CRITICAL)
- [x] Fase 3: MVC aplicado, app inicia, `/health` e `/produtos` OK

#### Projeto 2 — ecommerce-api-legacy
- [x] Fase 1: Node.js/Express detectado
- [x] Fase 2: 10 findings
- [x] Fase 3: MVC aplicado, `/api/admin/financial-report` retorna 200

#### Projeto 3 — task-manager-api
- [x] Fase 1: Python/Flask Task Manager detectado
- [x] Fase 2: 9 findings
- [x] Fase 3: config extraída, `/health` e `/tasks` OK

---

## D) Como Executar

### Pré-requisitos

- Python 3.10+
- Node.js 18+
- Cursor IDE (ou Claude Code para invocação `/refactor-arch`)

### Invocar a skill

**Cursor:** mencione `@refactor-arch` ou peça para executar a skill de refatoração arquitetural no projeto atual.

**Claude Code:**
```bash
cd code-smells-project
claude "/refactor-arch"
```

### Validar refatoração

```bash
# Projeto 1
cd code-smells-project
pip install -r requirements.txt
python app.py
curl http://localhost:5000/health
curl http://localhost:5000/produtos

# Projeto 2
cd ecommerce-api-legacy
npm install
node src/app.js
curl http://localhost:3000/api/admin/financial-report

# Projeto 3
cd task-manager-api
pip install -r requirements.txt
python app.py
curl http://localhost:5000/health
curl http://localhost:5000/tasks
```

### Relatórios

- [reports/audit-project-1.md](reports/audit-project-1.md)
- [reports/audit-project-2.md](reports/audit-project-2.md)
- [reports/audit-project-3.md](reports/audit-project-3.md)
