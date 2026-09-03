---
name: antigravity-cli
description: Integração avançada com Google Antigravity CLI (agy) — orquestração multi-agente, subagentes dinâmicos, workflows autonomous, systematic debugging, self-evolution e DEVORQ executor. Ativa quando: usuário menciona antigravity, agy, /agents, /tasks, /fork, /goal, /grill-me, /resume, /rewind, delegação de tarefas complexas, orchestration, multi-agent, autonomous workflow, ou precisa de execução paralela via agent skills. Também ativa para debugging complexo, refatoração automática, ou quando o contexto exceder complexidade que demande subdivisão em múltiplas frentes.
version: 1.0.0
author: Fernando Dos Santos (Nando)
license: MIT
compatibility:
  required: [bash, context7-mcp, subagent-driven-development]
  optional: [claude-code, opencode, any-agent-harness]
metadata:
  hermes:
    tags: [antigravity, agy, orchestration, multi-agent, autonomous, debugging, self-evolution, devorq]
    related_skills: [devorq-auto, devorq-mode, systematic-debugging, subagent-driven-development, scope-guard]
    agy_commands: [/agents, /tasks, /fork, /goal, /grill-me, /resume, /rewind, /permissions, /model, /skills, /mcp]
    model_strategy:
      architecture: analytical-model
      implementation: balanced-model
      refactoring: fast-model
      debugging: reasoning-model
      validation: deep-model
---

# ANTIGRAVITY-CLI v1.0.0

## Propósito

Esta skill transforma o Google Antigravity CLI (agy) em um mecanismo de execução, orquestração, pesquisa, implementação, validação e evolução contínua dentro do fluxo do agente.

**Quando ativar esta skill:**
- Usuário menciona `agy`, `antigravity`, `/agents`, `/tasks`, `/fork`
- Tarefa requer múltiplas frentes paralelas (arquitetura, backend, frontend, banco, testes)
- Contexto excede complexidade que demande subdivisão
- Debugging complexo ou sistemática de debugging permanente
- Modo autonomous ou self-improvement
- DEVORQ workflow (Discover, Evaluate, Validate, Optimize, Refine, Qualify)

## Arquitetura

```
antigravity-cli/
├── SKILL.md                          # Este arquivo (meta, triggers, integração)
├── orchestrator/
│   ├── dispatcher.sh                 # Detecta complexidade e distribui tarefas
│   ├── agent-spawner.sh              # Cria subagentes dinâmicos via agy
│   └── consolidator.sh               # Consolida resultados de múltiplos agentes
├── agents/
│   ├── architect.md                  # Prompt para agente de arquitetura
│   ├── backend.md                    # Prompt para agente de backend
│   ├── frontend.md                   # Prompt para agente de frontend
│   ├── database.md                   # Prompt para agente de banco de dados
│   ├── testing.md                   # Prompt para agente de testes
│   └── debugging.md                 # Prompt para agente de debugging
├── workflows/
│   ├── devorq-executor.sh           # Pipeline DEVORQ completo
│   ├── autonomous-project.sh        # Projeto autônomo completo
│   ├── systematic-debugging.sh       # Engine de debugging sistemático
│   └── continuous-refactor.sh        # Refatoração contínua self-improve
├── hooks/
│   ├── pre-execution.hook           # Hook pre-execução (lint, safety, reminder)
│   ├── post-execution.hook          # Hook post-execução (validate, document)
│   └── on-error.hook                # Hook em caso de erro
├── memory/
│   ├── session.json                  # Estado da sessão atual
│   ├── context-inheritance.sh       # Herança de contexto entre subagentes
│   └── task-graph.json              # Grafo de tarefas e dependências
├── skills/
│   ├── agy-invocation.md            # Como invocar agy
│   ├── slash-commands.md            # Referência de slash commands
│   └── agent-skills.md              # Agent Skills no agy
├── prompts/
│   ├── task-decomposition.md         # Decomposição de tarefas complexas
│   ├── result-synthesis.md          # Síntese de resultados
│   └── model-selection.md           # Seleção inteligente de modelos
├── adapters/
│   ├── agy-adapter.sh               # Adapter principal agy
│   ├── claude-code-adapter.sh       # Bridge para Claude Code
│   └── opencode-adapter.sh          # Bridge para OpenCode
├── diagnostics/
│   ├── health-check.sh              # Verifica saúde do ambiente agy
│   ├── context-analyzer.sh          # Analisa complexidade do contexto
│   └── agent-monitor.sh             # Monitora agentes em execução
├── self-evolution/
│   ├── lesson-extractor.sh          # Extrai aprendizados de cada execução
│   ├── pattern-detector.sh          # Detecta padrões recorrentes
│   └── knowledge-updater.sh         # Atualiza base de conhecimento
├── knowledge/
│   ├── lessons-learned.md           # Lições aprendidas
│   ├── patterns.md                  # Padrões identificados
│   ├── anti-patterns.md            # Anti-padrões a evitar
│   ├── fix-history.md               # Histórico de correções
│   └── architecture-decisions.md    # Decisões arquiteturais
└── docs/
    ├── agy-quick-reference.md       # Referência rápida agy
    └── integration-guide.md         # Guia de integração
```

## Fluxo Principal

### 1. Detecção de Complexidade

Quando uma tarefa é detectada, analise sua complexidade:

```bash
# 使用 diagnostics/context-analyzer.sh
./diagnostics/context-analyzer.sh "<descricao da tarefa>"
# Retorna: LOW | MEDIUM | HIGH | VERY_HIGH
```

**Critérios de complexidade:**
- **LOW**: Task simples, implementação direta
- **MEDIUM**: Task com 2-3 componentes, pode continuar direto
- **HIGH**: Task com múltiplas frentes, requer subdivisão
- **VERY_HIGH**: Task extremamente complexa, requer múltiplos subagentes

### 2. Estratégia de Execução

| Complexidade | Estratégia |
|--------------|------------|
| LOW | Execução direta no agente atual |
| MEDIUM | Pode continuar direto, mas considere agy como executor complementar |
| HIGH | Criar 2-3 subagentes via `/fork` ou agy |
| VERY_HIGH | Orquestração completa via `orchestrator/dispatcher.sh` |

### 3. Invocação do AGY

```bash
# Formato padrão de invocação
agy "<comando ou tarefa>"

# Com permissions específicas
agy --permissions="command(git),command(npm test)" "<tarefa>"

# Com modelo específico
agy --model=analytical "<tarefa>"

# Modo interativo (grill-me)
/grill-me <tarefa>
```

## Orchestrator — Divisão Inteligente de Trabalho

### dispatcher.sh

Para tarefas HIGH/VERY_HIGH, use o dispatcher:

```bash
./orchestrator/dispatcher.sh "<tarefa>" [agentes_disponíveis]
# Exemplo:
./orchestrator/dispatcher.sh "Implementar sistema de pagamentos" "architect,backend,frontend,database,testing"
```

**Fluxo do Dispatcher:**
1. Analisa a tarefa
2. Decompoem em subtarefas
3. Identifica dependências
4. Distribui para agentes disponíveis
5. Consolida resultados

### agent-spawner.sh

Cria subagentes dinâmicos:

```bash
./agents/agent-spawner.sh <tipo> <subtarefa> <contexto>
# Tipos: architect | backend | frontend | database | testing | debugging | security | docs
```

### consolidator.sh

Consolida resultados:

```bash
./orchestrator/consolidator.sh <task-id>
# Elimina duplicidades
# Gera síntese final
# Valida consistência
```

## DEVORQ Executor

Execute cada tarefa pelo pipeline DEVORQ:

### Pipeline

```
Discover  → O que precisa ser feito?
Evaluate  → Qual a melhor abordagem?
Validate  → A abordagem é válida?
Optimize  → Como otimizar?
Refine    → Refinar implementação
Qualify   → A implementação está pronta?
```

### devorq-executor.sh

```bash
./workflows/devorq-executor.sh "<tarefa>" [fase_inicial]
# Fases: discover | evaluate | validate | optimize | refine | qualify
# Se não especificar, inicia em discover
```

## Systematic Debugging Engine

Mecanismo permanente para erros, falhas, exceções, testes quebrados:

### Pipeline

```
Detect    → Identificar que ocorreu um erro
Reproduce → Reproduzir o erro consistentemente
Analyze   → Analisar causa raiz
Isolate   → Isolar o componente problemático
Fix       → Aplicar correção
Validate  → Validar que a correção funciona
Document  → Documentar o problema e solução
Prevent   → Adicionar safeguards para prevenir regressão
```

### systematic-debugging.sh

```bash
./workflows/systematic-debugging.sh "<erro>" [contexto]
# Execução automática quando erro é detectado
```

### Fluxo Automático

1. **Erro detectado** → Hook `on-error.hook` dispara
2. **Reproduzir** → Executar novamente com verbose
3. **Analisar** → Consultar `knowledge/fix-history.md`
4. **Isolar** → Identificar componente exato
5. **Fix** → Aplicar correção
6. **Validate** → Rodar testes
7. **Document** → Atualizar `knowledge/fix-history.md`
8. **Prevent** → Adicionar teste de regressão

## Continuous Refactoring (Self-Improve Mode)

```bash
./workflows/continuous-refactor.sh [target] [scope]
# target: arquivo, diretório, ou 'all'
# scope: quick | standard | deep
```

**Capacidades:**
- Identifica código duplicado
- Detecta violations de SOLID/DRY/KISS
- Sugere melhorias
- Aplica automaticamente se `scope=quick`
- Gera relatório se `scope=standard|deep`

## Self-Evolution System

### Objetivo

A skill aprende com:
- Erros anteriores
- Correções realizadas
- Padrões encontrados
- Feedbacks recebidos
- Decisões arquiteturais

### Fluxo de Aprendizado

1. Após cada execução, extrair aprendizados
2. Atualizar `knowledge/lessons-learned.md`
3. Detectar novos padrões → `knowledge/patterns.md`
4. Identificar anti-padrões → `knowledge/anti-patterns.md`
5. Atualizar histórico → `knowledge/fix-history.md`
6. Registrar decisões → `knowledge/architecture-decisions.md`

### lesson-extractor.sh

```bash
./self-evolution/lesson-extractor.sh <resultado> <tarefa_original>
# Extrai lições aprendidas e atualiza base de conhecimento
```

## Integração com AGY Commands

### Core Commands

| Command | Uso | Quando Usar |
|---------|-----|-------------|
| `/resume` | Retomar sessão anterior | Retomar tarefa após interrupção |
| `/rewind` | Retroceder N passos | Desfazer decisões ruins |
| `/rename` | Renomear sessão/thread | Organizar projeto |
| `/permissions` | Gerenciar permissões | Configurar ambiente |
| `/model` | Selecionar modelo | Trocar estratégia de modelo |
| `/tasks` | Listar tarefas | Ver progresso |
| `/agents` | Painel de agentes | Monitorar subagentes |
| `/skills` | Gerenciar skills | Carregar/descarregar |
| `/mcp` | MCP servers | Integrar ferramentas |
| `/goal` | Executar até conclusão | Tarefa completa sem interrupção |
| `/grill-me` | Perguntar antes de implementar | Clariﬁcar requisitos |
| `/schedule` | Agendar execução | Tarefas recorrentes |
| `/browser` | Habilitar browser | Necessita web scraping |

### Agent Skills (agy)

```bash
# Listar skills disponíveis
agy /skills

# Carregar skill
agy /skills load <skill-name>

# Criar skill customizada
agy /skills create <skill-name> <description>
```

## Seleção Inteligente de Modelos

| Contexto | Modelo | Estratégia |
|----------|--------|------------|
| Arquitetura | `analytical` | Análise profunda, múltiplas abordagens |
| Implementação | `balanced` | Equilíbrio entre velocidade e qualidade |
| Refatoração | `fast` | Rápido, focado em mudanças precisas |
| Debugging | `reasoning` | Raciocínio lógico, causa raiz |
| Validação | `deep` | Verificação minuciosa |

```bash
# Invocar com modelo específico
agy --model=reasoning "Analyze this error stack trace"
```

## Integração com Claude Code

```bash
# Bridge para Claude Code
./adapters/claude-code-adapter.sh "<comando>"

# Funcionalidades:
# - Envia tarefas para agy
# - Recebe resultados
# - Valida saídas
# - Consolida contexto
```

## Integração com OpenCode

```bash
# Bridge para OpenCode
./adapters/opencode-adapter.sh "<comando>"

# Funcionalidades:
# - Executa workflows agy
# - Cria pipelines híbridos
# - Compartilha contexto entre agentes
```

## Hooks

### pre-execution.hook

Executado antes de qualquer tarefa:
- Verificar lint
- Safety checks
- Reminders

### post-execution.hook

Executado após cada tarefa:
- Validar saída
- Documentar resultado
- Extrair aprendizados

### on-error.hook

Executado quando erro ocorre:
- Aciona Systematic Debugging Engine
- Registra em `knowledge/fix-history.md`

## Modo Autonomous Project

```bash
./workflows/autonomous-project.sh "<intent>" [iterations]
```

**Pipeline executado automaticamente:**
1. Análise → 2. Planejamento → 3. Arquitetura → 4. Implementação → 5. Testes → 6. Debugging → 7. Refatoração → 8. Documentação → 9. Validação → 10. Deploy Readiness

## Critérios de Excelência

Toda saída deve seguir:
- Clean Architecture
- SOLID (Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion)
- DRY (Don't Repeat Yourself)
- KISS (Keep It Simple, Stupid)
- YAGNI (You Aren't Gonna Need It)
- Hexagonal Architecture
- Domain Driven Design
- Secure by Default
- Observability First
- Testability First

## Health Check

```bash
./diagnostics/health-check.sh
# Verifica:
# - agy instalado e configurado
# - Permissões corretas
# - Modelos disponíveis
# - Conectividade
# - MCP servers
```

## Exemplos de Uso

### Exemplo 1: Tarefa Complexa

```bash
# Usuário: "Implementar sistema de autenticação JWT com refresh tokens"

# 1. Analisar complexidade
./diagnostics/context-analyzer.sh "Implementar sistema de autenticação JWT com refresh tokens"
# → Output: VERY_HIGH

# 2. Dispatcher distribuindo
./orchestrator/dispatcher.sh "Implementar sistema de autenticação JWT" "architect,backend,frontend,database,testing"

# 3. Cada agente executa DEVORQ pipeline
# architect: descobre estrutura, avalia opções, valida arquitetura
# backend: implementa serviço, otimiza queries, refina código
# frontend: constrói UI, valida UX, qualifica entrega
# database: projeta schema, otimiza índices, valida migrations
# testing: cria testes, valida cobertura, qualifica release

# 4. Consolidator une resultados
./orchestrator/consolidator.sh <task-id>
```

### Exemplo 2: Debugging

```bash
# Erro detectado: "Teste de integração quebrou após refatoração"

# Systematic Debugging Engine acionado
./workflows/systematic-debugging.sh "Teste de integração quebrou" --context="refatoração do service de auth"

# Pipeline executado:
# Detect: ✓ Erro identificado
# Reproduce: ✓ Teste executado novamente - falha consistente
# Analyze: ✓ Causa: mock não atualizado após mudança de interface
# Isolate: ✓ Componente: AuthServiceTest::testRefreshToken
# Fix: ✓ Atualizado mock para nova interface
# Validate: ✓ Teste passando
# Document: ✓ Registrado em fix-history.md
# Prevent: ✓ Adicionado teste de контраaktuação de interface
```

### Exemplo 3: Self-Improve

```bash
# Modo self-improve
./workflows/continuous-refactor.sh --target="src/Services" --scope=deep

# Resultado:
# - 3 duplicações identificadas
# - 2 violations SOLID detectadas
# - 5 otimizações sugeridas
# - Relatório gerado em /tmp/refactor-report.md
```

## Contexto e Estado

### session.json

Mantém estado da sessão atual:
```json
{
  "task_id": "abc123",
  "complexity": "HIGH",
  "agents": ["backend", "frontend"],
  "phase": "evaluate",
  "started_at": "2026-05-30T10:00:00Z",
  "artifacts": []
}
```

### task-graph.json

Grafo de tarefas e dependências:
```json
{
  "nodes": [
    {"id": "arch", "type": "architect", "status": "done"},
    {"id": "backend", "type": "backend", "status": "running", "depends_on": ["arch"]}
  ]
}
```

## Notas de Implementação

1. **Sempre use `agy`** como executor complementar para tarefas complexas
2. **Subagentes são independentes** — cada um tem contexto limpo
3. **Consolidação é obrigatória** — elimina duplicidades e gera síntese
4. **Self-evolution é contínuo** — cada execução melhora a base de conhecimento
5. **Debugging é sistemático** — nunca patch-and-pray
6. **Modelo deve ser selecionado** estrategicamente por contexto

---

**Versão:** 1.0.0
**Criado em:** 2026-05-30
**Autor:** Fernando Dos Santos (Nando)
**Baseado em:** Antigravity CLI Documentation (context7)
