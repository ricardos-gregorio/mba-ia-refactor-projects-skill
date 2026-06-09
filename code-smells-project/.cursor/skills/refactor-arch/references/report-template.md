# Template de Relatório de Auditoria (Fase 2)

Use este template exato. Substitua placeholders com dados reais do projeto.

```markdown
================================
ARCHITECTURE AUDIT REPORT
================================
Project: <nome-do-projeto>
Stack:   <linguagem> + <framework>
Files:   <N> analyzed | ~<LOC> lines of code

## Summary
CRITICAL: <n> | HIGH: <n> | MEDIUM: <n> | LOW: <n>

## Findings

### [CRITICAL] <Título do anti-pattern>
File: <caminho>:<linha-inicio>-<linha-fim>
Description: <o que foi encontrado>
Impact: <consequência>
Recommendation: <ação corretiva>

### [HIGH] <Título>
File: <caminho>:<linhas>
Description: ...
Impact: ...
Recommendation: ...

### [MEDIUM] <Título>
File: <caminho>:<linhas>
Description: ...
Impact: ...
Recommendation: ...

### [LOW] <Título>
File: <caminho>:<linhas>
Description: ...
Impact: ...
Recommendation: ...

================================
Total: <N> findings
================================
```

## Regras de formatação

1. Findings **ordenados por severidade** (CRITICAL primeiro, LOW por último).
2. Cada finding **deve** ter caminho de arquivo e linhas exatas (use leitura de código, não estimativas).
3. Mínimo **5 findings** por projeto.
4. Inclua pelo menos **1 CRITICAL ou HIGH**.
5. Se houver APIs deprecated, inclua finding MEDIUM com tag `[Deprecated API]`.
6. Título do anti-pattern deve corresponder ao catálogo (ou nome descritivo equivalente).

## Salvamento

Salve o relatório em:
- `code-smells-project` → `reports/audit-project-1.md`
- `ecommerce-api-legacy` → `reports/audit-project-2.md`
- `task-manager-api` → `reports/audit-project-3.md`

Caminho relativo a partir da raiz do monorepo (`../../reports/` a partir do projeto).
