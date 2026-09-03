# Guia de Integração — Antigravity CLI

## Visão Geral

Esta skill integra o Google Antigravity CLI (agy) com workflows de agente, permitindo:
- Orquestração multi-agente
- Execução paralela de tarefas
- Self-evolution contínuo
- Debugging sistemático

## Arquitetura de Integração

```
┌─────────────────────────────────────────────┐
│           Agente Principal (OpenCode)       │
│                                             │
│  ┌───────────────────────────────────────┐  │
│  │      Skill: antigravity-cli           │  │
│  │                                       │  │
│  │  orchestrator/  → Dispatch to AGY     │  │
│  │  agents/        → Agent prompts       │  │
│  │  workflows/     → DEVORQ pipeline     │  │
│  │  diagnostics/  → Health & analysis   │  │
│  │  self-evolution/→ Learning system     │  │
│  │  knowledge/     → Persistent memory   │  │
│  └───────────────────────────────────────┘  │
│                    │                        │
│                    ▼                        │
│  ┌───────────────────────────────────────┐  │
│  │         AGY (Google Antigravity)      │  │
│  │                                       │  │
│  │  /agents  /tasks  /goal  /grill-me   │  │
│  │  subagents  hooks  skills  models     │  │
│  └───────────────────────────────────────┘  │
└─────────────────────────────────────────────┘
```

## Como Usar

### 1. Invocação Direta

```bash
# Via adapter
./adapters/agy-adapter.sh invoke "Implementar auth JWT"

# Via workflow
./workflows/devorq-executor.sh "Implementar auth JWT"
```

### 2. Divisão de Tarefas

```bash
# Alta complexidade - múltiplos agentes
./orchestrator/dispatcher.sh "Implementar sistema de pagamentos" "backend,frontend,database,testing"
```

### 3. Debugging Sistemático

```bash
# Automaticamente ao detectar erro
./workflows/systematic-debugging.sh "Teste quebrou" --context="após refatoração"
```

### 4. Projeto Autônomo

```bash
# Execução completa sem intervenção
./workflows/autonomous-project.sh "Criar API de usuários" 10
```

## Fluxo de Dados

```
User Intent
    │
    ▼
context-analyzer.sh (determina complexidade)
    │
    ├── LOW/MEDIUM ─────► agy (execução direta)
    │
    └── HIGH/VERY_HIGH ─► dispatcher.sh
                               │
                               ▼
                        agent-spawner.sh (N agentes)
                               │
                               ▼
                        [Execução paralela]
                               │
                               ▼
                        consolidator.sh
                               │
                               ▼
                        self-evolution/
                        lesson-extractor.sh
                               │
                               ▼
                        knowledge/ (atualizado)
```

## Modelo de Seleção

| Contexto | Modelo | Justificativa |
|----------|--------|---------------|
| Arquitetura | analytical | Análise profunda necessária |
| Implementação | balanced | Equilíbrio ideal |
| Refatoração | fast | Mudanças precisas, rápidas |
| Debugging | reasoning | Raciocínio causal |
| Validação | deep | Verificação minuciosa |

## Permissões

Configure em `~/.gemini/antigravity-cli/settings.json`:

```json
{
  "permissions": {
    "allow": [
      "command(git)",
      "command(npm test)",
      "command(npm run build)"
    ],
    "deny": [
      "command(rm -rf)",
      "command(docker system prune)"
    ]
  }
}
```

## Hooks Customizados

Adicione em `~/.gemini/antigravity-cli/hooks.json`:

```json
{
  "antigravity-cli/lint": {
    "PostToolUse": [
      {
        "matcher": "run_command",
        "hooks": [
          { "type": "command", "command": "./lint.sh", "timeout": 10 }
        ]
      }
    ]
  }
}
```

## Plugins

A skill pode ser extendida via plugins:

```
~/.gemini/antigravity-cli/plugins/
└── custom-plugin/
    ├── plugin.json
    ├── mcp_config.json
    ├── hooks.json
    ├── skills/
    ├── agents/
    └── rules/
```

## Troubleshooting

### agy não responde
```bash
# Verificar instalação
agy --version

# Health check
./diagnostics/health-check.sh
```

### Agentes não iniciam
```bash
# Verificar /agents panel
agy /agents

# Listar tasks
agy /tasks list
```

### Context overflow
```bash
# Reduzir complexidade
./diagnostics/context-analyzer.sh "sua tarefa"

# Rewind sessão
agy /rewind 10
```

## Próximos Passos

1. Execute `./diagnostics/health-check.sh`
2. Teste `./workflows/devorq-executor.sh` com uma task simples
3. Explore `./knowledge/` para ver o sistema de aprendizado
4. Customize `./agents/` com prompts específicos do seu projeto

---

**Versão**: 1.0.0
**Compatibilidade**: OpenCode, Claude Code, outros harnesses
**Dependências**: agy >= 2.0, bash >= 4.0
