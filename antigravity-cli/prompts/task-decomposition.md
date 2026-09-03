# Decomposição de Tarefas Complexas

## Quando Usar

Use este prompt quando:
- Tarefa excede ~30 minutos de trabalho
- Múltiplas áreas de expertise necessárias
- Muitas dependências externas
- Incerteza sobre escopo

## Técnica de Decomposição

### 1. Top-Down

```
Tarefa Grande
    ├── Componente A
    │   ├── Sub-tarefa A1
    │   └── Sub-tarefa A2
    ├── Componente B
    │   ├── Sub-tarefa B1
    │   └── Sub-tarefa B2
    └── Componente C
        ├── Sub-tarefa C1
        └── Sub-tarefa C2
```

### 2. By Workflow

```
Análise
    ├── Entender requisitos
    ├── Identificar stakeholders
    └── Definir scope

Design
    ├── Arquitetura
    ├── Data model
    └── API contracts

Implementation
    ├── Core features
    ├── Integrations
    └── Edge cases

Validation
    ├── Unit tests
    ├── Integration tests
    └── E2E tests

Deploy
    ├── Staging deploy
    ├── Smoke tests
    └── Production deploy
```

## Critérios de Subdivisão

| Critério | threshold |
|----------|------------|
| Tempo | > 30 min → subdividir |
| Complexidade | > 5 deps → subdividir |
| Expertise | > 2 áreas → subdividir |
| Risco | > 1 ponto de falha → subdividir |

## Output

Deixe a decomposição explícita:

```
## Tarefa: [nome]

## Decomposição

1. [Sub-tarefa 1] - ~15min
   - Dependencies: none
   - Owner: [agente]

2. [Sub-tarefa 2] - ~20min
   - Dependencies: [Sub-tarefa 1]
   - Owner: [agente]

3. [Sub-tarefa 3] - ~25min
   - Dependencies: [Sub-tarefa 1, Sub-tarefa 2]
   - Owner: [agente]

## Timeline

[Diagrama de Gantt simples]
```
