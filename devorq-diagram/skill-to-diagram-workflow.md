# Skill → Diagram Workflow

Workflow específico para quando o usuário envia o texto de uma skill (markdown) e pede o fluxograma visual.

> **Contexto:** este workflow é a especialidade central desta skill. Skills modernas têm estrutura previsível (frontmatter + fases + sub-passos + outputs + loops de evolução), e essa estrutura mapeia 1:1 para um diagrama visual canônico.

---

## INPUT ESPERADO

```markdown
---
name: <skill-name>
description: <descrição>
---

# Título

## FASE 0 — ...
## FASE 1 — ...
## FASE 2 — ...
...
```

Pode ser também:
- AGENTS.md
- Runbook técnico
- RFC
- Procedimento operacional
- Documentação de processo

A heurística de extração funciona em qualquer texto estruturado com cabeçalhos hierárquicos.

---

## PASSO 1 — PARSE DO ESQUELETO

### 1.1 Frontmatter → metadados do diagrama

```yaml
name: code-review        →  Título: "FLUXO: SKILL DE CODE-REVIEW"
description: ...         →  Tagline (max 12 palavras, resumida)
```

### 1.2 H1 / H2 → nós principais

Cada `## FASE N` (ou `## STEP N`, `## N.`) vira um **nó numerado de fluxo principal**.

| Marcador no texto | Vira no diagrama |
|---|---|
| `## FASE 0 — Identificação` | Nó 1 (azul) "Identificação" |
| `## FASE 1 — Mapeamento` | Nó 2 (azul/verde) "Mapeamento" |
| `## FASE 2 — Análise` | Nó 3 |
| `## FASE 3 — Geração` | Nó 4 |

Limite: máximo **8 nós** no fluxo principal. Se a skill tiver mais que isso, agrupe em **macro-fases** (ex: "Reconhecimento" agrupando FASES 0+1).

### 1.3 H3 / lista numerada → sub-passos dentro de container

Quando uma fase tem sub-passos numerados, eles viram **cards dentro de um container** (não nós soltos no fluxo principal).

```markdown
## FASE 2 — Debug Sistemático
1. Isolar a pane
2. Encontrar a causa raiz
3. Checar Context7
4. Consultar documentação oficial
5. Validar e testar a solução
```

→ Vira:

```
┌─────────────────────────────────────┐
│ 4. SYSTEMATIC DEBUGGING (container) │
│                                     │
│  [1. Isolar a pane]                 │
│       ↓                             │
│  [2. Encontrar a causa raiz]        │
│       ↓                             │
│  [3. Checar Context7]               │
│       ↓                             │
│  [4. Consultar documentação]        │
│       ↓                             │
│  [5. Validar e testar]              │
│                                     │
└─────────────────────────────────────┘
```

---

## PASSO 2 — DETECTE O SUBPROCESSO CENTRAL (CONTAINER ROXO)

Toda skill tem um **núcleo** — a fase onde a "mágica" acontece. Essa fase merece destaque visual.

### Heurísticas para identificar o núcleo:

1. **Fase com mais sub-passos** (geralmente 4+ sub-itens numerados)
2. **Fase que dá nome à skill** (ex: skill "code-review" → fase de "Análise" é o núcleo)
3. **Fase que aparece em destaque na descrição do frontmatter** (palavra-chave repetida)
4. **Fase explicitamente marcada como "OBRIGATÓRIA" ou "CORE"**

A fase identificada como núcleo:
- Vai dentro de um **container roxo** (`#EDE9FE` bg, `#8B5CF6` border)
- Recebe o título destacado em caps, fonte 16–18px
- Tem padding extra (24px)
- Os sub-passos viram cards menores **dentro** do container

---

## PASSO 3 — DETECTE PONTOS DE DECISÃO

Procure por padrões textuais de decisão:

| Padrão no texto | Componente visual |
|---|---|
| "Se X, então Y. Se não, Z." | Diamante com SIM/NÃO |
| "Verifique se… caso contrário…" | Diamante |
| "Validação: passou? falhou?" | Diamante |
| Listas com `if/else`, `quando/caso` | Diamante |
| Checkpoints "Validar antes de…" | Diamante (gate) |

Cada decisão vira um **diamante verde** (papel: decisão), com:
- Pergunta no formato curto: "Problema resolvido?", "É lição nova?"
- 2 saídas labeladas: SIM (verde `#10B981`) / NÃO (vermelho `#EF4444`)

---

## PASSO 4 — DETECTE OUTPUTS E REGISTROS

Procure por verbos de saída:

| Padrão | Card amarelo (registro) |
|---|---|
| "Registrar lição aprendida" | Sim |
| "Documentar no CHANGELOG" | Sim |
| "Salvar resultado em…" | Sim |
| "Gerar relatório" | Sim |
| "Atualizar a skill" | Sim (laranja se for evolução) |

Outputs viram **cards amarelos** (`#FEF3C7` bg, `#F59E0B` border) com lista de bullets do conteúdo registrado.

---

## PASSO 5 — DETECTE LOOPS DE EVOLUÇÃO

Skills modernas têm um **ciclo de aprendizado**. Procure por:

- "Repetir o ciclo"
- "Evolução contínua"
- "A cada X, a skill fica mais inteligente"
- "Iterar até…"
- "Aplicar lição aprendida na próxima execução"

Quando encontrar, adicione:
- Card final **verde** "Evolução contínua" (✓ ciclo)
- **Seta de retorno** (curva Bezier) do card final ao primeiro nó
- Label da seta: "Novas tarefas, novos desafios, mais aprendizado"

Esse é o "respiro" do diagrama — sinaliza que o sistema é vivo.

---

## PASSO 6 — MONTE O ASIDE "SOBRE A SKILL"

À direita do container central, adicione uma caixa **com borda tracejada** contendo 3–5 bullets sobre:

| Bullet | Origem no texto |
|---|---|
| Capacidade adquirida | Frontmatter `description` (primeira frase) |
| Tem changelog/versionamento? | Procure por menção de "version", "changelog" |
| Baseada em lições reais? | Procure por "lição aprendida", "validado", "battle-tested" |
| Stack/MCPs requeridos | Procure por "compatibility", "depende de", "MCP" |
| Quando NÃO usar | Procure por "anti-padrões", "não use quando" |

Estilo: borda tracejada `2px dashed`, cor da paleta dominante da skill (geralmente roxo).

---

## PASSO 7 — MONTE A FAIXA "EM RESUMO"

No rodapé, sequência horizontal de **6–9 ícones+labels** que sintetizam o ciclo completo. É o TL;DR visual.

Como derivar:
1. Pegue cada nó principal (ou agrupamento de nós relacionados)
2. Reduza a 1 verbo + ícone semântico
3. Conecte com seta horizontal `→`

Exemplo (do diagrama de referência):
```
Problema  →  Debug      →  Resolveu  →  Registra  →  Compara  →  Atualiza/  →  Skill     →  Ciclo
aconteceu    Sistemático                lição                     Cria          mais         contínuo
                                        aprendida                 Skill         forte
   ⚠️           🔍            ✅           📋          ⚖️           ✨            💪           🔄
```

Estilo da faixa:
- Container com borda tracejada azul
- Padding 24px
- Items equiespaçados
- Cada item: ícone (32px) + label (10–11px, 2 linhas máx)

---

## PASSO 8 — APLIQUE O DESIGN SYSTEM

Para cada nó identificado nos passos 1–7, aplique:

### Mapa de cor por papel detectado

| Papel detectado | Cor |
|---|---|
| Início, planejamento, frontmatter | Azul |
| Execução, agente em ação | Verde |
| Detecção de problema, alerta | Laranja |
| Subprocesso (container central) | Roxo |
| Decisão (diamante) | Verde (com SIM/NÃO labels) |
| Registro de output | Amarelo |
| Atualização/criação | Laranja |
| Skill mais forte / evolução | Vermelho/Coral |
| Versionamento/changelog | Ciano |
| Ciclo / evolução contínua | Verde |

### Iconografia funcional

Para cada nó, escolha o ícone do `references/icon-library.md` que melhor represente o **verbo do título**.

### Microcopy

Reescreva descrições para ≤15 palavras com verbo no infinitivo:

| Texto original (skill) | Microcopy do nó |
|---|---|
| "Antes de qualquer análise, execute o reconhecimento do projeto verificando manifests..." | "Detectar stack via manifests do projeto" |
| "Identifique padrões textuais de decisão como 'se X então Y'" | "Mapear pontos de decisão no texto" |

---

## PASSO 9 — VALIDE COM O USUÁRIO

Antes de gerar o SVG final, mostre ao usuário um **plano em texto** com:

```
Skill detectada: code-review
Nós principais identificados:
  1. [Azul] Identificação da Stack
  2. [Verde] Mapeamento Estrutural
  3. [Roxo, container] ANÁLISE PROFUNDA (núcleo)
       3.1 Segurança
       3.2 Arquitetura
       3.3 Bugs
       3.4 Débitos técnicos
  4. [Amarelo] Geração do relatório
  5. Diamante: Aprovado para produção?
       SIM → [Verde] Entrega
       NÃO → volta ao 3
  6. [Verde, ciclo] Evolução contínua

Aside: 4 bullets sobre Stack auto-detect, MCPs, lições, anti-padrões
Faixa "EM RESUMO": 7 ícones (Stack → Mapa → Análise → Bugs → Relatório → Decisão → Ciclo)

Confirma esse esqueleto? Posso gerar o SVG.
```

Só gere o SVG após confirmação. Esse passo evita retrabalho — economiza tokens e tempo.

---

## CHECKLIST FINAL

Antes de entregar:

- [ ] Frontmatter virou título + tagline
- [ ] Cada FASE virou nó numerado
- [ ] Sub-passos da fase mais densa estão dentro de container roxo
- [ ] Pontos de decisão viraram diamantes com SIM/NÃO
- [ ] Outputs viraram cards amarelos
- [ ] Loop de evolução tem seta de retorno
- [ ] Aside "Sobre a Skill" presente
- [ ] Faixa "EM RESUMO" no rodapé
- [ ] Cores semânticas aplicadas
- [ ] Ícones funcionais (não decorativos)
- [ ] Microcopy ≤15 palavras
- [ ] Validado com usuário antes do SVG final
