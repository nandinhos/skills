# Referência Rápida — Antigravity CLI (agy)

## Comandos Core

| Comando | Descrição | Exemplo |
|---------|-----------|---------|
| `/resume` | Retomar sessão anterior | `/resume` |
| `/rewind` | Retroceder N passos | `/rewind 5` |
| `/rename` | Renomear thread | `/rename my-task` |
| `/permissions` | Gerenciar permissões | `/permissions` |
| `/model` | Selecionar modelo | `/model analytical` |
| `/tasks` | Listar tarefas | `/tasks list` |
| `/agents` | Painel de agentes | `/agents` |
| `/skills` | Gerenciar skills | `/skills list` |
| `/mcp` | MCP servers | `/mcp list` |
| `/open` | Abrir URL no browser | `/open https://...` |
| `/usage` | Ver uso de recursos | `/usage` |
| `/logout` | Encerrar sessão | `/logout` |

## Comandos de Execução

| Comando | Descrição | Exemplo |
|---------|-----------|---------|
| `/goal` | Executar até conclusão | `/goal Implementar auth JWT` |
| `/grill-me` | Perguntar antes de implementar | `/grill-me Refatorar controller` |
| `/schedule` | Agendar execução | `/schedule "0 9 * * *" npm test` |
| `/browser` | Habilitar browser | `/browser` |

## Agent Skills

```bash
# Listar skills
agy /skills list

# Carregar skill
agy /skills load <skill-name>

# Criar skill
agy /skills create <name> <description>

# Remover skill
agy /skills remove <skill-name>
```

## Permissions

```json
{
  "permissions": {
    "allow": ["command(git)", "command(npm test)"],
    "deny": ["command(rm -rf)"]
  }
}
```

## Configurações

```json
{
  "model": "gemini-2-5-pro",
  "temperature": 0.7,
  "maxTokens": 8192
}
```

## Modelos Disponíveis

| Modelo | Uso |
|--------|-----|
| `analytical` | Análise profunda |
| `balanced` | Equilíbrio velocidade/qualidade |
| `fast` | Respostas rápidas |
| `reasoning` | Raciocínio lógico |
| `deep` | Verificação minuciosa |

## Plugins

Estrutura de plugins:
```
~/.gemini/antigravity-cli/
├── plugins/
│   └── <plugin_name>/
│       ├── plugin.json
│       ├── mcp_config.json
│       ├── hooks.json
│       ├── skills/
│       ├── agents/
│       └── rules/
└── import_manifest.json
```

## Subagentes

```bash
# Via /agents panel
/agents

# Criar subagente
agy --agent=<type> <task>

# Tipos: architect, backend, frontend, database, testing, debugging, security, docs
```

## Hooks

```json
{
  "hook-name": {
    "PreToolUse": [
      { "matcher": "run_command", "hooks": [{ "type": "command", "command": "./check.sh" }] }
    ],
    "PostToolUse": [
      { "matcher": "run_command", "hooks": [{ "type": "command", "command": "./lint.sh" }] }
    ]
  }
}
```

## Troubleshooting

| Problema | Solução |
|----------|---------|
| agy não encontrado | Verificar PATH ou reinstalar |
| Permissão negada | Verificar ~/.gemini permissions |
| Model unavailable | Listar modelos disponíveis com `/model list` |
| Session stuck | Usar `/resume` ou `/rewind` |

---

**Versão**: 1.0.0
**Atualizado**: 2026-05-30
