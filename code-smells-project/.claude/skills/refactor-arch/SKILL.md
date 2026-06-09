---
name: refactor-arch
description: >-
  Audits legacy web APIs for MVC/SOLID violations and refactors them to MVC.
  Use when the user invokes /refactor-arch, asks for architecture audit,
  code smell detection, or MVC refactoring on Python/Flask or Node.js/Express projects.
disable-model-invocation: true
---

# refactor-arch — Auditoria e Refatoração Arquitetural

Skill agnóstica de tecnologia para analisar, auditar e refatorar APIs web legadas para o padrão MVC.

## Regras globais

1. Execute **sempre** as 3 fases em ordem: Análise → Auditoria → Refatoração.
2. **Nunca** modifique arquivos antes da confirmação explícita do usuário na Fase 2.
3. Leia os arquivos de referência em `references/` antes de cada fase.
4. Adapte heurísticas à stack detectada (Python/Flask ou Node.js/Express).
5. Preserve o comportamento externo da API (mesmos endpoints, status codes e contratos JSON).

## Referências

| Arquivo | Uso |
|---------|-----|
| [references/project-analysis.md](references/project-analysis.md) | Fase 1 — detecção de stack e arquitetura |
| [references/anti-patterns-catalog.md](references/anti-patterns-catalog.md) | Fase 2 — catálogo de anti-patterns |
| [references/report-template.md](references/report-template.md) | Fase 2 — formato do relatório |
| [references/mvc-guidelines.md](references/mvc-guidelines.md) | Fase 3 — estrutura MVC alvo |
| [references/refactoring-playbook.md](references/refactoring-playbook.md) | Fase 3 — transformações concretas |

---

## Fase 1 — Análise do Projeto

**Objetivo:** mapear stack, domínio e arquitetura atual.

### Passos

1. Identifique arquivos-fonte (ignore `node_modules`, `__pycache__`, `.git`, `venv`, `*.db`).
2. Leia `requirements.txt`, `package.json`, entry points (`app.py`, `app.js`, `index.js`).
3. Aplique heurísticas de [project-analysis.md](references/project-analysis.md).
4. Imprima o resumo no formato abaixo.

### Formato de saída (Fase 1)

```
================================
PHASE 1: PROJECT ANALYSIS
================================
Language:      <linguagem>
Framework:     <framework + versão se disponível>
Dependencies:  <principais dependências>
Domain:        <domínio da aplicação>
Architecture:  <descrição da organização atual>
Source files:  <N> files analyzed
DB tables:     <tabelas identificadas ou N/A>
================================
```

---

## Fase 2 — Auditoria

**Objetivo:** cruzar código contra o catálogo e gerar relatório estruturado.

### Passos

1. Leia [anti-patterns-catalog.md](references/anti-patterns-catalog.md) e [report-template.md](references/report-template.md).
2. Varra todos os arquivos-fonte buscando sinais de detecção do catálogo.
3. Para cada finding: registre severidade, arquivo, linhas exatas, descrição, impacto e recomendação.
4. Ordene findings por severidade: CRITICAL → HIGH → MEDIUM → LOW.
5. Gere o relatório seguindo o template.
6. Salve em `../../reports/audit-project-N.md` (N = 1 code-smells, 2 ecommerce-api-legacy, 3 task-manager-api).
7. Imprima o relatório no console.
8. **PARE** e pergunte:

```
Phase 2 complete. Proceed with refactoring (Phase 3)? [y/n]
```

**Não prossiga** até receber confirmação explícita (`y`, `yes`, `sim`).

---

## Fase 3 — Refatoração

**Objetivo:** reestruturar para MVC e validar funcionamento.

**Pré-requisito:** confirmação do usuário na Fase 2.

### Passos

1. Leia [mvc-guidelines.md](references/mvc-guidelines.md) e [refactoring-playbook.md](references/refactoring-playbook.md).
2. Crie estrutura MVC adaptada à stack (ver guidelines).
3. Extraia configuração hardcoded para módulo `config/`.
4. Separe Models (dados/queries), Controllers (fluxo/validação) e Views/Routes (roteamento).
5. Centralize error handling em middleware/handler.
6. Mantenha entry point claro (`app.py` ou `src/app.js`).
7. Elimine anti-patterns CRITICAL e HIGH encontrados na Fase 2.
8. Valide:

**Python/Flask:**
```bash
pip install -r requirements.txt
python app.py   # ou python src/app.py
curl http://localhost:5000/health
# teste endpoints principais documentados no projeto
```

**Node.js/Express:**
```bash
npm install
node src/app.js
curl http://localhost:3000/...
# use api.http como referência de endpoints
```

### Formato de saída (Fase 3)

```
================================
PHASE 3: REFACTORING COMPLETE
================================
New Project Structure:
<árvore de diretórios>

Validation
  ✓ Application boots without errors
  ✓ All endpoints respond correctly
  ✓ Zero CRITICAL/HIGH anti-patterns remaining
================================
```

Se validação falhar, corrija e revalide antes de concluir.
