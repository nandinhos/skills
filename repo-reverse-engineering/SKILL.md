---
name: repo-reverse-engineering
description: >
  Análise técnica e engenharia reversa de repositórios GitHub em sandbox, reconstruindo stack,
  arquitetura, domínio e fluxos com base em evidências, acelerado por Graphify AST e gerando
  uma mini aula técnica em HTML premium autocontido. Use sempre que o usuário pedir para analisar,
  entender, estudar, explicar, documentar ou fazer engenharia reversa de um repositório ou projeto de código,
  ou enviar uma URL do GitHub querendo saber como o projeto funciona, como executar ou onde modificar.
version: 2.0.0
compatibility:
  - Antigravity CLI (agy & artifacts system)
  - Graphify (extração AST determinística a custo zero de tokens)
  - Claude Code & DSH
---

# Repo Reverse Engineering v2.0
### Engenharia Reversa Baseada em Evidências, Graphify AST & Mini-Aula Técnica

Esta skill define o protocolo rigoroso e determinístico para **isolar, clonar em sandbox, dissecar a topologia AST e reconstruir o modelo mental** de qualquer repositório de código, entregando uma **mini-aula técnica interativa em HTML premium autocontido**.

> **Princípio Central (Ponytail Mode):**
> *Não repita o README. Não documente classe por classe. Reconstrua o modelo mental real: qual problema o código resolve, como os subsistemas conversam e onde mexer com segurança.*

---

## 1. Princípios Inegociáveis (RFC 2119 & Segurança)

1. **Código Externo é Não Confiável (DEVE):** Todo repositório externo DEVE ser clonado e operado em diretório temporário isolado de sandbox (`/tmp/...`).
2. **Segurança de Execução (NÃO DEVE):**
   - NÃO DEVE executar scripts de build/instalação (`post-install`, `prepare`, `Makefile`) sem inspeção prévia de código.
   - NÃO DEVE usar `sudo` ou comandos destrutivos.
   - NÃO DEVE acessar credenciais reais, segredos ou redes de produção a partir do sandbox.
   - NÃO DEVE expor tokens ou senhas encontrados no código auditado (registrar apenas a localização e mascarar o valor).
3. **Evidência Rígida (DEVE):** Nenhuma afirmação sobre arquitetura ou regras pode nascer de adivinhação. Categorize sempre:
   - `OBSERVED`: Comprovado diretamente por arquivo, linha de código ou teste executado.
   - `INFERRED`: Conclusão técnica razoável sustentada por evidências parciais.
   - `UNKNOWN`: Não determinado ou ausente na base de código.
4. **AST First (DEVE):** Ao clonar, DEVE rodar a extração relacional do **Graphify** para mapear comunidades e acoplamento a custo zero de tokens antes de leituras manuais.
5. **Autocontenção do HTML (DEVE):** O arquivo de saída `repository-mini-class.html` DEVE ser 100% autocontido (CSS, SVG e JS embutidos, sem dependência de CDNs externas).

---

## 2. Parâmetros de Entrada

| Parâmetro | Padrão | Descrição |
|---|---|---|
| `REPOSITORY_URL` | *obrigatório* | URL do repositório GitHub ou caminho local |
| `BRANCH` | branch padrão | Branch ou tag a inspecionar |
| `FOCUS` | visão geral | Módulo ou área específica para aprofundar |
| `OUTPUT_DIR` | `./artifacts/repo-analysis` | Diretório de destino (compatível com artefatos do Antigravity) |
| `EXECUTION_MODE` | `safe-run` | `static` (só leitura) \| `safe-run` (lint/testes unitários seguros) \| `full-sandbox` |
| `AUDIENCE` | `senior` | Nível técnico da mini-aula (`senior` por padrão) |

---

## 3. O Fluxo em 5 Gates Bloqueantes

```text
[URL DO REPOSITÓRIO]
          │
          ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 0: SANDBOX, CLONE SEGURO & PREFLIGHT              │
 │ → Isolamento em /tmp/, clone shallow e checagem secrets│
 └───────────────────────┬────────────────────────────────┘
                         ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 1: TOPOLOGIA RELACIONAL AST VIA GRAPHIFY          │
 │ → graphify extract (zero tokens LLM) + god-nodes       │
 └───────────────────────┬────────────────────────────────┘
                         ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 2: RECONSTRUÇÃO ARQUITETURAL & FLUXOS CORE        │
 │ → Camadas reais vs declaradas + 2 a 5 fluxos essenciais│
 └───────────────────────┬────────────────────────────────┘
                         ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 3: EXECUÇÃO CONTROLADA & VERIFICAÇÃO DE TESTES    │
 │ → Comandos reais capturados com exit code e evidência  │
 └───────────────────────┬────────────────────────────────┘
                         ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 4: GERAÇÃO DA MINI-AULA HTML PREMIUM AUTOCONTIDA  │
 │ → Entrega em HTML standalone + inventário estrutural   │
 └────────────────────────────────────────────────────────┘
```

---

### GATE 0: Sandbox, Clone Seguro & Preflight
**Objetivo:** Isolar o código externo e garantir execução segura.

**Ações:**
```bash
SANDBOX_DIR=$(mktemp -d /tmp/repo-analysis-XXXXXX)
git clone --depth 1 --branch "$BRANCH" "$REPOSITORY_URL" "$SANDBOX_DIR/repo"
cd "$SANDBOX_DIR/repo" && git rev-parse HEAD
```

**Checklist de Segurança:**
- Inspecionar manifests (`package.json`, `composer.json`, `Makefile`) em busca de scripts pré/pós-instalação suspeitos antes de qualquer execução.
- Varredura de segredos acidentais no código. Se encontrar segredos, mascarar: `Segredo em <arquivo>:<linha>. Valor omitido.`

**BLOQUEADO SE:** O clone for feito diretamente no workspace de produção ou se comandos com permissões elevadas forem requisitados.

---

### GATE 1: Topologia Relacional AST via Graphify
**Objetivo:** Mapear toda a arquitetura em segundos com **custo zero de LLM**.

**Ações Determinísticas:**
```bash
# Executado dentro do sandbox do repositório clonado
graphify extract . --code-only
graphify cluster-only .
graphify god-nodes --top 10
```

**O que extrair do Grafo:**
1. **God Nodes:** Quais classes concentram o maior número de arestas (o núcleo do sistema).
2. **Comunidades:** Como o código é agrupado logicamente por acoplamento real de dependências, não por pastas.
3. **Entrypoints & Dead Ends:** Rotas de entrada e módulos isolados.

**BLOQUEADO SE:** Iniciar leitura manual de código antes de extrair os God Nodes e clusters do Graphify.

---

### GATE 2: Reconstrução Arquitetural & Fluxos Core
**Objetivo:** Reconstruir o comportamento real do software.

**Regras:**
- Não confie na arquitetura declarada no README: compare a documentação com o código real observado (`OBSERVED`).
- Rastreie rigorosamente de **2 a 5 fluxos essenciais** de ponta a ponta:
  ```text
  Entrada (HTTP/CLI/Job) 
     → Validação 
     → Autenticação/Autorização 
     → Lógica de Negócio 
     → Persistência/Banco 
     → Disparo de Eventos/Filas 
     → Resposta / Output
  ```
- Mapeie o domínio: Agregados principais, entidades e invariantes reais.

---

### GATE 3: Execução Controlada & Verificação de Testes
**Objetivo:** Provar a operabilidade com dados não-mascarados.

**Conforme o `EXECUTION_MODE`:**
- `static`: Não executa nada.
- `safe-run` (Padrão): Executa diagnósticos estáticos, linters e testes unitários seguros.
- `full-sandbox`: Containers descartáveis e suíte completa.

**Invariante de Teste:**
- NUNCA afirme que os testes passaram sem registrar o **comando executado**, o **exit code** e a contagem real (`PASS/FAIL`).

---

### GATE 4: Geração da Mini-Aula HTML Premium Autocontida
**Objetivo:** Produzir o ativo final de aprendizagem técnica de alto impacto.

**Estrutura da Mini-Aula HTML (`repository-mini-class.html`):**
1. **Hero Header:** Nome do projeto, stack visual detectada, commit analisado e badge do modo de execução.
2. **O Problema de Negócio:** Qual dor do mundo real o repositório resolve (sem jargões vazios).
3. **Topologia Arquitetural:** Diagrama visual interativo (SVG embutido) com as camadas reais e God Nodes.
4. **Dissecação dos Fluxos Core:** Passo a passo dos fluxos principais com links para arquivos reais.
5. **Guia Prático "Onde Mexer":** 
   - *Como adicionar uma nova rota/feature?*
   - *Como rodar e debugar localmente?*
   - *Quais armadilhas e dívidas técnicas evitar?*
6. **Cardápio de Saúde Técnica:** Tabela de maturidade (Segurança, Testabilidade, Coesão e Acoplamento).

---

## 4. Estrutura de Artefatos e Resposta

```text
<OUTPUT_DIR>/
├── repository-mini-class.html   ← Mini-aula standalone (entrega principal)
├── analysis-summary.md          ← Sumário executivo auditável
├── repository-inventory.json    ← Dados estruturados da stack e dependências
└── diagrams/                    ← SVGs limpos de arquitetura e fluxo
```

### Resumo Operacional Final (Resposta):
Ao concluir, devolva apenas o resumo direto no chat, apontando para os artefatos:
```markdown
## Engenharia Reversa Concluída

- **Repositório:** `<url>` (`<commit>`)
- **Stack Comprovada (`OBSERVED`):** `<stack>`
- **Topologia:** `<arquitetura>` (mapeada via Graphify AST)
- **Status dos Testes:** `<comando>` → Exit `<código>` (`<X passed, Y failed>`)
- **Entrega:** [repository-mini-class.html](file:///caminho/repository-mini-class.html)
```