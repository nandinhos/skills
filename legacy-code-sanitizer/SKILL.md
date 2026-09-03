---
name: legacy-code-sanitizer
description: >
  Protocolo determinístico de auditoria, mapeamento de vulnerabilidades e plano cirúrgico
  de sanitização para bases de código legadas (PHP/Laravel). Combina análise relacional AST (Graphify),
  validação de código upstream (Context7 MCP), taxonomia formal (SEC/BUG/CSM/PER) e 4 gates bloqueantes
  RFC 2119 em relatório consolidado de baixo blast radius.
version: 2.0.0
compatibility:
  - Context7 MCP (validação de correções contra documentação oficial upstream)
  - Graphify (análise relacional de god-nodes e acoplamentos AST a custo zero de LLM)
  - Antigravity CLI (agy)
  - Claude Code & DSH
---

# Legacy Code Sanitizer v2.0
### Protocolo Determinístico de Auditoria, Segurança & Higienização de Código Legado

Esta skill estabelece o processo formal e determinístico para **auditar, classificar e prescrever mitigações cirúrgicas** para bases de código legadas sem risco de regressão.

> **Princípio Fundamental (Ponytail Mode):**
> *Entender a causa raiz antes de qualquer edição. O menor diff funcional e seguro vence.*  
> Proibido reescrever sistemas inteiros quando um patch seguro e testável resolve a vulnerabilidade.

---

## 1. Princípios Inegociáveis (RFC 2119 & Idioma)

1. **Idioma Obrigatório (DEVE):** Todo o relatório, análise, descrições e títulos DEVEM ser emitidos em **Português do Brasil (pt-BR)**. Nomes técnicos e padrões de indústria permanecem em inglês (ex: SQL Injection, CSRF, DTO).
2. **Modo Estritamente Read-Only na Análise (DEVE):** A auditoria NÃO DEVE alterar arquivos de código, esquemas de banco ou configurações de produção. Toda mitigação é planejada e contratada antes de ser executada.
3. **Sem Inflação de Artefatos (NÃO DEVE):** É PROIBIDO criar dúzias de arquivos Markdown soltos. A entrega DEVE ser consolidada em **um único relatório canônico autocontido** (`SANITIZATION-REPORT.md`), contendo sumário executivo, score de maturidade, tabela de achados e o roadmap em bloco JSON estruturado.
4. **Validação Upstream (DEVE):** Toda correção prescrita DEVE ser confrontada com a documentação oficial recente via **Context7 MCP** ou referências canônicas (PHP 8.2–8.4 e Laravel moderno).

---

## 2. Quando Ativar

Ative esta skill diante de:
- Preparação para upgrade de framework (ex: Laravel 5/6/7 para versões modernas).
- Auditoria de segurança pré-produção ou due diligence técnica.
- Varredura de vulnerabilidades clássicas (SQL Injection, XSS, autenticação insegura, bugs ocultos).
- Gatilhos de intenção: `sanitizar legado`, `auditoria PHP`, `vulnerabilidades legado`, `roadmap de normalização`, `segurança legado`.

---

## 3. O Fluxo em 4 Gates Bloqueantes

```text
[BASE LEGADA IDENTIFICADA]
          │
          ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 0: ESCOPO, ISOLAMENTO & PREFLIGHT                 │
 │ → Validação de permissões, ambiente e status read-only │
 └───────────────────────┬────────────────────────────────┘
                         ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 1: ANÁLISE RELACIONAL AST & DEPENDÊNCIAS          │
 │ → Hotspots via Graphify (god-nodes) + composer audit   │
 └───────────────────────┬────────────────────────────────┘
                         ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 2: TRIAGEM TAXONÔMICA & CLASSIFICAÇÃO             │
 │ → Matriz de Vulnerabilidades (SEC, BUG, CSM, PER)      │
 └───────────────────────┬────────────────────────────────┘
                         ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 3: PLANO CANÔNICO DE SANITIZAÇÃO (MENOR DIFF)     │
 │ → Validação via Context7 e emissão do SANITIZATION-REP │
 └────────────────────────────────────────────────────────┘
```

---

### GATE 0: Escopo, Isolamento & Preflight
**Objetivo:** Garantir que o trabalho de auditoria seja não-destrutivo.

**Checklist Obrigatório:**
- [ ] O diretório raiz do projeto legado foi identificado.
- [ ] A execução está travada em modo **Read-Only** (sem commits, sem modificações automáticas).
- [ ] Presença de arquivos de configuração críticos verificada (`composer.json`, `.env.example`).

**BLOQUEADO SE:** Houver execução de scripts de escrita não auditados ou comandos destrutivos.

---

### GATE 1: Análise Relacional AST & Dependências
**Objetivo:** Mapear o coração do legado a custo zero de tokens antes de varrer arquivos.

**Ações Determinísticas:**
1. **Graphify AST First:** Se o repositório possuir grafo (`graphify-out/graph.json`), execute:
   ```bash
   graphify god-nodes --top 10
   ```
   Isso identifica imediatamente as God Classes e arquivos de maior acoplamento/risco.
2. **Auditoria de Dependências:**
   ```bash
   composer audit 2>/dev/null || true
   ```
   Registrar CVEs ativas e pacotes abandonados.

**BLOQUEADO SE:** Iniciar leitura manual e cega de dezenas de arquivos sem antes mapear a arquitetura via AST.

---

### GATE 2: Triagem Taxonômica

Todo problema identificado DEVE ser enquadrado estritamente em uma das categorias abaixo com seu respectivo ID e classificação de severidade (**CRÍTICO**, **ALTO**, **MÉDIO**, **BAIXO**):

#### 1. Segurança (Security - SEC)
| ID | Vulnerabilidade | Padrão Típico no Legado | Risco |
|---|---|---|---|
| `SEC-001` | SQL Injection | Concatenação em `mysql_query`, `whereRaw`, `$db->query` | **CRÍTICO** |
| `SEC-002` | Cross-Site Scripting (XSS) | `echo`, `print`, Blade `{!! $var !!}` sem escape | **ALTO** |
| `SEC-003` | CSRF Ausente | Rotas `POST`/`PUT`/`DELETE` sem middleware de verificação de token | **ALTO** |
| `SEC-004` | Path Traversal / LFI | `include($var)`, `require($_GET['p'])` sem sanitização | **CRÍTICO** |
| `SEC-005` | Remote Code Execution | Uso de `eval()`, `exec()`, `passthru()`, `assert()` dinâmico | **CRÍTICO** |
| `SEC-006` | Auth Bypass / Senhas Fracas | Senhas em MD5/SHA1 puro, falta de verificação de sessão | **CRÍTICO** |
| `SEC-007` | Upload Desprotegido | `move_uploaded_file` sem validação de MIME type e extensão | **ALTO** |
| `SEC-008` | Deserialização Insegura | `unserialize()` direto de cookies ou entradas de usuário | **CRÍTICO** |
| `SEC-009` | Segredos Hardcoded | Senhas de banco, chaves de API e tokens expostos no código | **ALTO** |
| `SEC-010` | SSRF | `file_get_contents` ou cURL acessando URLs de entrada de usuário | **ALTO** |

#### 2. Bugs Ocultos & Robustez (BUG)
| ID | Problema | Padrão Típico | Severidade |
|---|---|---|---|
| `BUG-001` | Null Pointer / Undefined Index | Acesso a índices de array/objetos sem checagem prévia (`isset`, `??`) | **MÉDIO** |
| `BUG-002` | Type Juggling Inseguro | Comparações soltas com `==` em vez de tipagem estrita `===` | **MÉDIO** |
| `BUG-003` | Transações Desprotegidas | Múltiplas mutações no banco sem `DB::transaction` ou rollback | **ALTO** |
| `BUG-004` | Memory Leaks & Resource Locks | Cursos de banco ou ponteiros de arquivo abertos sem fechamento | **MÉDIO** |
| `BUG-005` | Exception Handling Oculto | Blocos `try { ... } catch (\Exception $e) {}` vazios (silenciando falhas) | **ALTO** |

#### 3. Code Smells & Arquitetura (CSM)
| ID | Padrão | Critério |
|---|---|---|
| `CSM-001` | Métodos Monolíticos | Métodos ou controllers com mais de 150 linhas |
| `CSM-002` | God Class | Classes com mais de 25 métodos ou múltiplas responsabilidades descoladas |
| `CSM-003` | Lógica de Negócio em Views | Consultas SQL ou chamadas a serviços diretamente dentro do template/Blade |

#### 4. Performance (PER)
| ID | Gargalo | Padrão Típico |
|---|---|---|
| `PER-001` | N+1 Queries | Consultas executadas dentro de loops `foreach` sem eager loading (`with`) |
| `PER-002` | Consultas sem Índices | Filtros frequentes em colunas sem índice ou sem paginação (`get()` em tabelas grandes) |

---

### GATE 3: Plano Canônico de Sanitização (O Menor Diff)
**Objetivo:** Prescrever a correção cirúrgica baseada na documentação oficial recente.

**Diretrizes de Mitigação (Context7 Grounding):**
- **Sintaxe PHP Moderna:** Substituir comparações soltas por tipagem estrita (`declare(strict_types=1);`), operador nullsafe (`?->`), `match` e type hints modernos.
- **ORM Seguro:** Converter queries concatenadas em consultas parametrizadas do Eloquent/PDO com binding seguro.
- **Validação:** Exigir Form Requests ou validadores determinísticos para entradas de usuário.

---

## 4. Contrato de Saída: `SANITIZATION-REPORT.md`

Toda a auditoria é entregue em um documento único autocontido estruturado da seguinte forma:

```markdown
# Relatório de Sanitização & Auditoria de Código Legado

## 1. Sumário Executivo & Score de Maturidade
- **Data da Auditoria:** [Data]
- **Arquivos Auditados:** [Quantidade]
- **Score de Maturidade Global:** [0 a 100]
  - *Segurança:* [0-100] (Peso 35%)
  - *Robustez & Bugs:* [0-100] (Peso 30%)
  - *Qualidade de Código:* [0-100] (Peso 20%)
  - *Performance:* [0-100] (Peso 15%)

## 2. Matriz de Vulnerabilidades e Achados (Priorizada)

### [CRÍTICO] SEC-001: SQL Injection em `app/Repositories/UserRepository.php:142`
- **CWE:** CWE-89
- **Impacto:** Permite extração total do banco de dados e bypass de autenticação.
- **Código Observado (`OBSERVED`):**
  ```php
  $result = $db->query("SELECT * FROM users WHERE email = '" . $_POST['email'] . "'");
  ```
- **Correção Prescrita (Menor Diff via Context7):**
  ```php
  $user = DB::table('users')->where('email', $request->input('email'))->first();
  ```
- **Critério de Aceite:** O input é validado e o parâmetro passa por prepared statement com binding.

## 3. Roadmap Estruturado de Normalização (JSON)
```json
{
  "project": "legado-exemplo",
  "generated_at": "2026-09-03T02:45:00Z",
  "score_global": 48,
  "phases": [
    {
      "phase": 1,
      "name": "Mitigação Crítica de Segurança (P0)",
      "blocking": true,
      "items": [
        {
          "id": "SEC-001",
          "file": "app/Repositories/UserRepository.php",
          "lines": "140-145",
          "severity": "CRITICAL",
          "effort": "low"
        }
      ]
    }
  ]
}
```
