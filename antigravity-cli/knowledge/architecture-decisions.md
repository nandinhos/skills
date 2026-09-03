# Decisões Arquiteturais (ADR)

Registro de decisões arquiteturais importantes.

---

## Formato

```
## ADR-XXX: TÍTULO
**Data**: YYYY-MM-DD
**Status**: Proposed | Accepted | Deprecated
**Contexto**: Situação que motivou a decisão
**Decisão**: O que foi decidido
**Consequências**: Prós e contras
```

---

## Decisões

### ADR-001: Criação da Skill antigravity-cli
**Data**: 2026-05-30
**Status**: Accepted
**Contexto**: Necessidade de integrar Google Antigravity CLI com workflows de agente
**Decisão**: Criar skill modular com orchestrator, agents, workflows, self-evolution
**Consequências**:
- Positivo: Integração completa com agy, subagentes, Devorq pipeline
- Positivo: Self-evolution contínuo
- Negativo: Complexidade inicial alta
- Negativo: Curva de aprendizado

### ADR-002: Arquitetura de Módulos
**Data**: 2026-05-30
**Status**: Accepted
**Contexto**: Como organizar componentes da skill
**Decisão**: Separar em orchestrator/, agents/, workflows/, diagnostics/, self-evolution/, knowledge/
**Consequências**:
- Positivo: Separação de responsabilidades
- Positivo: Fácil de estender
- Negativo:many arquivos para manter

### ADR-003: Pipeline DEVORQ
**Data**: 2026-05-30
**Status**: Accepted
**Contexto**: Metodologia de execução de tarefas
**Decisão**: Discover → Evaluate → Validate → Optimize → Refine → Qualify
**Consequências**:
- Positivo: Garante análise completa antes de implementar
- Positivo: Validação em cada fase
- Negativo: Mais tempo inicial
- Negativo: Pode ser overkill para tasks simples

---

## Índice

| ADR | Título | Status |
|-----|--------|--------|
| 001 | Criação da Skill antigravity-cli | Accepted |
| 002 | Arquitetura de Módulos | Accepted |
| 003 | Pipeline DEVORQ | Accepted |
