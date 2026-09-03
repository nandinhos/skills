---
name: beer-and-code-refactoring
description: Metodologia sistemática para refatoração de sistemas legados em 6 macro-fases. Use quando o usuário mencionar refatoração de sistema legado, modernização de código antigo, engenharia reversa de sistema, ou qualquer variação de "legado", "código velho", "sistema antigo para modernizar", "migração de sistema legado". Esta skill fornece um processo técnico reproduzível para preservar regra de negócio enquanto moderniza sistemas críticos.
---

# Beer and Code — Refatoração de Sistemas Legados

Metodologia sistemática em 6 macro-fases para refatoração segura de sistemas legados.

> **Princípio fundamental**: refatoração de legado não começa no código. Começa em observabilidade, entendimento operacional, documentação comportamental, estabilização e engenharia reversa da regra de negócio.

---

## Visão Geral das 6 Macro-Fases

| Fase | Objetivo | Output |
|------|----------|--------|
| 1. Isolamento | Clonar ambiente produtivo | Ambiente containerizado e determinístico |
| 2. Observabilidade | Expor falhas ocultas | Sistema com logs, warnings, tracing ativos |
| 3. Normalização | Estabilização mínima | Sistema previsível e rastreável |
| 4. Engenharia Reversa | Capturar comportamento real | Documentação do sistema real em operação |
| 5. Modernização | Refatoração modular | Novo código em arquitetura moderna |
| 6. Validação | Comparar comportamentos | Prova de equivalência funcional |

---

## Fase 1 — Isolamento do Ambiente

**Objetivo**: Criar um clone idêntico e isolado do ambiente produtivo.

### Ações

1. Identificar stack completa:
   - linguagem e versão
   - banco de dados e versão
   - web server / engine
   - variáveis de ambiente
   - timezone, locale, encoding

2. Criar container Docker com:
   - mesma versão do PHP/outra linguagem
   - mesmas extensões
   - mesmo banco de dados
   - mesmas configurações
   - mesmas variáveis de ambiente

3. Validar que o sistema clonado reproduz o comportamento original

### Resultado Esperado
Ambiente determinístico onde qualquer comportamento observado é reproduzível.

### Checklist
- [ ] Stack identificada completamente
- [ ] Container criado com configurações idênticas
- [ ] Banco de dados clonado
- [ ] Sistema clonado responde igual ao original

---

## Fase 2 — Observabilidade Total

**Objetivo**: Transformar falhas invisíveis em informações acionáveis.

### Ações

1. Habilitar nível máximo de reporting:
   ```php
   error_reporting(E_ALL);
   ini_set('display_errors', '1');
   ```

2. Ativar logging detalhado:
   - logs de aplicação
   - logs de banco de dados (queries)
   - logs de requests HTTP
   - stack traces completos

3. Implementar monitoramento:
   - captura centralizada de erros
   - monitoramento de queries lentas
   - identificação de pontos frágeis

### Resultado Esperado
Sistema "fala" — qualquer anomalia gera evidência acionável.

### Checklist
- [ ] E_ALL ativo com display_errors
- [ ] Logs de aplicação configurados
- [ ] Query log do banco ativado
- [ ] Stack traces capturados
- [ ] Monitoramento centralizado funcional

---

## Fase 3 — Normalização (Pré-Refatoração)

**Objetivo**: Estabilizar o sistema com mínimo de alteração estrutural.

> **Regra de ouro**: NÃO alterar arquitetura, NÃO mudar regra de negócio, NÃO modernizar código ainda.

### Ações

Apenas estabilizar:
- corrigir erros críticos
- eliminar comportamento imprevisível
- restaurar consistência operacional

O sistema deve permanecer "feio", porém:
- previsível
- rastreável
- estável

### Resultado Esperado
Sistema operacionalmente estável, pronto para análise profunda.

### Checklist
- [ ] Erros críticos corrigidos
- [ ] Comportamentos imprevisíveis eliminados
- [ ] Sistema funcionando de forma determinística

---

## Fase 4 — Engenharia Reversa Comportamental

**Objetivo**: Capturar o comportamento real do sistema — não o que a documentação diz, mas o que ele realmente faz.

> **Princípio**: Na maioria dos sistemas antigos, o código mente, a documentação não existe, mas o comportamento em produção contém a regra de negócio real.

### Ações

1. **Análise operacional manual** — navegar cada módulo manualmente:
   - todas as telas
   - todos os fluxos
   - todos os botões
   - permissões e exceções
   - efeitos colaterais

2. **Documentar durante navegação**:
   - gravar áudio narrando cada ação
   - capturar screenshots
   - catalogar evidências por módulo

3. **Catalogar para cada anomalia encontrada**:
   | Campo | Descrição |
   |-------|-----------|
   | Módulo | Qual módulo |
   | Funcionalidade | O que faz |
   | Severidade | Crítica/Alta/Média/Baixa |
   | Impacto | Quem é afetado |
   | Passos | Como reproduzir |
   | Comportamento esperado | O que deveria acontecer |
   | Comportamento atual | O que acontece |
   | Evidências | Prints, logs |
   | Hipótese | Causa identificada |

### Resultado Esperado
Inventário completo do comportamento real do sistema.

### Checklist
- [ ] Todos os módulos navegados
- [ ] Fluxos principais testados
- [ ] Casos de borda explorados
- [ ] Evidências catalogadas
- [ ] Backlog técnico construído

---

## Fase 5 — Modernização Modular

**Objetivo**: Reimplementar cada módulo isoladamente na nova arquitetura.

### Estratégia

1. Selecionar módulo com menor acoplamento para iniciar

2. Reimplementar em nova arquitetura:
   - MVC moderno
   - separação de responsabilidades
   - padronização de código
   - organização de domínio

3. Manter:
   - mesmo banco de dados
   - mesmos dados reais
   - mesmos cenários operacionais

4. Validar comportamento equivalente antes de prosseguir

### Resultado Esperado
Módulo reimplementado com equivalência funcional comprovada.

### Checklist
- [ ] Módulo selecionado por ordem de complexidade
- [ ] Nova arquitetura aplicada
- [ ] Regra de negócio preservada
- [ ] Validação comparativa aprovada
- [ ] Deploy do módulo migrado

---

## Fase 6 — Validação e Comparação

**Objetivo**: Garantir equivalência funcional antes da substituição definitiva.

### Ações

Durante migração:
- sistema legado e novo coexistem
- resultados comparados lado a lado
- queries auditadas
- regras validadas

### Critérios de Aprovação
- Saída idêntica para mesmos inputs
- Performance dentro do aceitável
- Nenhum comportamento regressado
-覆盖覆盖率 mínimo de 80%

### Resultado Esperado
Migração segura com equivalência funcional comprovada.

### Checklist
- [ ] Testes comparativos executados
- [ ] Resultados validados lado a lado
- [ ] Regressões identificadas e corrigidas
- [ ] Equivalent functional comprovada

---

## Template: Inventário de Anomalias

```markdown
## Módulo: [Nome]
### Funcionalidade: [O que faz]

| Campo | Valor |
|-------|-------|
| Severidade | [Crítica/Alta/Média/Baixa] |
| Impacto | [Quem é afetado] |
| Passos para reprodução | 1. ... 2. ... 3. ... |
| Comportamento esperado | [Descrição] |
| Comportamento atual | [Descrição] |
| Evidências | [Links para prints/logs] |
| Hipótese técnica | [Causa identificada] |
| Dependências afetadas | [Lista] |

---

## Template: Handoff de Módulo Migrado

```markdown
## Módulo: [Nome]
### Status: [Em progresso/Completo/Bloqueado]

### Comportamento Validado
- [ ] Fluxo principal funciona
- [ ] Casos de borda tratados
- [ ] Permissões corretas

### Validação Comparativa
| Cenário | Esperado | Obtido | Status |
|---------|----------|--------|--------|
| ... | ... | ... | ✅/❌ |

### Pending Issues
- [ ] ...
```

---

## Quando Usar Esta Skill

Ative quando:
- Usuário menciona "refatorar sistema legado"
- Usuário menciona "modernizar código antigo"
- Usuário menciona "engenharia reversa" de sistema
- Usuário menciona "migração" de sistema crítico
- Usuário menciona "código velho" ou "sistema antigo"
- Projeto envolve preservation de regra de negócio durante modernização

**Não use para**:
- Sistemas novos (greenfield)
- Mudanças simples de código sem contexto de legado
- Projetos onde a regra de negócio já está documentada e testada