# Síntese de Resultados

## Quando Usar

Use após receber resultados de múltiplos agentes ou sub-tarefas:
- Após `consolidator.sh`
- Após divisão de tarefa complexa
- Ao final de cada iteração

## Técnicas de Síntese

### 1. Por Seção

Agregar por área:
- Backend: todas as contributions de backend
- Frontend: todas as contributions de frontend
- Database: todas as contributions de banco

### 2. Por Timeline

Agregar por ordem de execução:
- Fase 1: Análise
- Fase 2: Design
- Fase 3: Implementação
- etc.

### 3. Por Impacto

Agregar por impacto:
- Breaking changes
- New features
- Bug fixes
- Refactoring

## Eliminação de Duplicidades

```bash
# Encontrar duplicações
grep -h "^## " */outputs/*.md | sort | uniq -d

# Mostrar apenas únicas
grep -h "^## " */outputs/*.md | sort | uniq
```

## Checklist de Consolidação

- [ ] Todos os artefatos coletados?
- [ ] Duplicidades eliminadas?
- [ ] Conflitos resolvidos?
- [ ] Consistência verificada?
- [ ] Próximos passos definidos?
- [ ] Lições aprendidas registradas?

## Output Format

```markdown
# Síntese — [Projeto/Data]

## Visão Geral
[1-2 parágrafos do resultado]

## Principais Achados
- Finding 1
- Finding 2
- Finding 3

## Breaking Changes
- Change 1
- Change 2

## Novos Features
- Feature 1
- Feature 2

## Bugs Corrigidos
- Bug 1
- Bug 2

## Refatorações
- Refactor 1
- Refactor 2

## Dependências
- Dep 1
- Dep 2

## Riscos Identificados
- Risk 1
- Risk 2

## Próximos Passos
1. [ ] Action 1
2. [ ] Action 2
3. [ ] Action 3

## Lições Aprendidas
- Lesson 1
- Lesson 2
```
