---
name: excavate-knowledge
description: >
  Escava (varre) a pasta de projetos do usuário em busca de conhecimento reutilizável —
  lições aprendidas, erros/troubleshooting, padrões e convenções de código, boas práticas,
  skills existentes e configurações de harness (CLAUDE.md, .mcp.json, settings.json, .devorq) —
  classifica cada achado, valida as afirmações técnicas contra a documentação oficial (Context7),
  e apresenta um INVENTÁRIO organizado para o usuário coordenar o que promover a conhecimento.
  Só o que o usuário aprova é enviado ao hub dev-memory via MCP (memory_ingest para conhecimento,
  harness_capture para configs). Use SEMPRE que o usuário quiser "escavar", "minerar", "garimpar"
  ou "vasculhar" seus projetos por conhecimento, popular/alimentar o dev-memory a partir de projetos
  que já existem, consolidar lições espalhadas, ou capturar seu setup e padrões de código para reuso —
  mesmo que não diga "dev-memory" ou "skill" explicitamente.
---

# Escavação de Conhecimento

Descobre o conhecimento que já está espalhado pelos projetos do usuário e o transforma em
patrimônio reutilizável no hub **dev-memory**. Roda na máquina do usuário (onde os projetos
estão) e alimenta o hub remoto via MCP.

**Princípio central:** o agente **descobre, classifica e organiza** — o **usuário decide** o que
promover. Nunca ingira em massa sem coordenação. A inteligência pesada (sanitização de segredos,
deduplicação, curadoria) é do próprio hub; esta skill é a camada de descoberta + coordenação.

## Quando usar

Quando o usuário quer minerar projetos existentes por conhecimento/padrões/config para alimentar
o dev-memory, consolidar lições dispersas, ou capturar seu setup. Se o hub não estiver acessível
via MCP, avise e ofereça apenas o inventário (sem ingestão).

## Pré-requisitos

- As tools MCP do hub disponíveis: `memory_ingest`, `harness_capture`, `memory_search`, `harness_paths`.
  Se não estiverem, faça só a fase de inventário e diga ao usuário como conectar o MCP.
- Context7 disponível para validação documental (opcional, mas recomendado — ver Fase 2).

## Fluxo

### Fase 1 — Descoberta (determinística)

Rode o scanner para achar as fontes candidatas rapidamente, sem ler tudo ainda:

```bash
bash scripts/scan-projects.sh [PASTA]   # default: ~/projects
```

A saída é `CATEGORIA<TAB>CAMINHO`. Categorias: `lesson`, `troubleshooting`, `note`,
`devorq_lesson`, `doc`, `readme`, `convention`, `editorconfig`, `linter`, `harness_claude`,
`harness_mcp`, `harness_global`.

Confirme com o usuário a pasta a escavar antes de rodar, se não for a padrão.

### Fase 2 — Classificação + validação documental

Para cada candidato relevante, leia o conteúdo e classifique. Não trate arquivos gigantes por
inteiro — extraia os trechos com conhecimento acionável (uma lição, um erro+solução, uma regra).

Para cada peça de conhecimento, determine:

- **tipo**: `error` | `lesson` | `best_practice` | `workaround` | `architecture_decision` | `anti_pattern`
- **stack**: a tecnologia (Laravel, Docker, React…)
- **afirmação central**: a claim técnica em uma frase

Então **valide a afirmação contra a documentação oficial via Context7** (`resolve-library-id`
+ `query-docs`) quando for uma claim técnica sobre uma biblioteca/framework. Marque:

- ✅ **confirmado** — a doc oficial sustenta a afirmação
- ⚠️ **parcial/versão** — sustentado só em certas versões, ou parcialmente
- ❌ **contradiz** — a doc oficial contradiz (é workaround/antipadrão ou está desatualizado)
- ➖ **não-verificável** — convenção pessoal ou domínio sem doc oficial

Isso dá ao usuário base para decidir se promove. Padrões de codificação e convenções entram como
`best_practice`; configs de harness (`harness_*`) seguem por outra rota (Fase 4).

### Fase 3 — Inventário (para o usuário coordenar)

Antes de ingerir qualquer coisa, use `memory_search` para sinalizar o que já existe no hub
(evita duplicar) e apresente um **inventário organizado**, agrupado por categoria:

```
## ESCAVAÇÃO — <PASTA> (<N> candidatos, <M> peças de conhecimento)

### Conhecimento técnico
| # | tipo | título | stack | origem | doc oficial | já no hub? |
|---|------|--------|-------|--------|-------------|------------|
| 1 | error | ILIKE não funciona no SQLite | Laravel | projeto-x/TROUBLESHOOTING.md | ✅ confirmado | não |
| 2 | best_practice | Sempre Form Requests | Laravel | projeto-y/CONVENTIONS.md | ❌ contradiz | não |

### Padrões / convenções de código
...

### Configurações de harness
| harness | arquivos encontrados | projeto |
| claude-code | CLAUDE.md, .mcp.json | projeto-z |

### Recomendação
- Promover (alta confiança): #1, #4...
- Revisar antes: #2 (contradiz doc), #7 (parcial)...
- Ignorar (ruído/duplicado): #9...
```

Pergunte ao usuário **o que promover** (por número/faixa), o que revisar e o que descartar.
Não avance sem essa coordenação.

### Fase 4 — Ingestão do que foi aprovado

Só depois do OK do usuário:

- **Conhecimento** → `memory_ingest` (uma chamada por peça), passando `content` com o texto,
  `source` = `excavation`, `trigger` = o tipo, `project` = o projeto de origem. O hub sanitiza
  segredos, deduplica, cura e cria a memória como **pendente** — o usuário valida depois na UI.
- **Configs de harness** → `harness_capture`. Primeiro `harness_paths(harness)` para os caminhos
  recomendados, então leia os arquivos e envie como `files: [{path, content}]`. Segredos são
  redigidos no hub automaticamente.

Não reimplemente sanitização/dedup aqui — isso é responsabilidade do hub. Ao final, reporte o que
foi promovido e o que ficou de fora, e lembre o usuário de revisar as memórias pendentes no hub.

## Guardrails

- **Nunca ingira sem a coordenação do usuário** (Fase 3 é obrigatória). O objetivo é o usuário
  decidir o que vira conhecimento, não despejar tudo.
- **Não exponha segredos no inventário.** Se um arquivo contém credenciais, marque "[contém
  segredos — serão redigidos]" em vez de mostrar o valor. A redação final é do hub.
- **Respeite o volume.** Em muitos projetos, priorize por sinal (troubleshooting, lessons,
  conventions primeiro; README/docs genéricos por último) e diga ao usuário o que foi deixado de
  fora, nunca truncando em silêncio.
- **Se o MCP do hub não estiver disponível**, entregue o inventário mesmo assim e explique como
  conectar — o inventário já tem valor sozinho.
