---
name: nando-diagram
description: Gera diagramas técnicos profissionais (architecture, workflow, sequence, data-flow, lifecycle/state) como arquivos HTML autocontidos com SVG, tema claro/escuro e export PNG/SVG — a partir de descrição em linguagem natural ou de código Mermaid. Motor JSON-IR com validação de layout antes de renderizar (nunca desenha SVG na mão). Ative quando o usuário pedir para "criar diagrama", "desenhar o fluxo", "mapear a arquitetura", "diagrama de sequência", "fluxo de dados", "máquina de estado", "lifecycle", "diagrama de estados", "visualizar o pipeline", "documentar visualmente a arquitetura", "converter/embelezar Mermaid", ou variações. Roda 100% local (node puro, sem npx, sem rede, sem instalar nada).
license: MIT
metadata:
  version: "1.0"
  author: nandodev
  based_on: tt-a1i/archify (MIT, v2.11) + Cocoon-AI/architecture-diagram-generator (MIT, v1.0)
  engine: JSON-IR renderers (node >=18, zero deps de runtime)
---

# nando-diagram

Skill nativa de diagramação. Motor **vendorizado do archify (MIT)** — vive inteiro dentro desta
pasta, sem dependência de terceiros em runtime. Você **autora um spec JSON tipado**, o motor
**valida o layout** e **renderiza** um HTML autocontido. Nunca desenhe SVG na mão.

> Atribuição (obrigatória, MIT): motor de tt-a1i/archify, baseado em Cocoon-AI. Ver `LICENSE`.
> Guia detalhado por modo do upstream: `UPSTREAM-archify.md`.

## Setup

- Requer `node >= 18`. O CLI é `bin/archify.mjs` (nesta pasta). Não precisa `npm install`.
- Rodar a partir da base da skill: `node <base>/bin/archify.mjs <comando>`.

## Processo alinhado (siga nesta ordem)

```
1. ENTENDER   Fixe assunto + público + o UM job do diagrama. Escolha o tipo (tabela abaixo).
2. AUTORAR    Escreva o spec JSON IR do tipo escolhido (schemas/ define os campos).
              Comece por um example de examples/ com topologia parecida e adapte.
3. VALIDAR    node bin/archify.mjs validate <tipo> spec.json
              └─ A GUARDA DE LAYOUT barra label largo demais / overlap ANTES de renderizar.
                 Se reclamar: encurte o label, mova detalhe para sublabel, ou aumente width.
4. RENDER     node bin/archify.mjs render <tipo> spec.json saida.html
5. CHECAR     node bin/archify.mjs check saida.html   (espera ok:true, exit 0)
6. REVISAR    Rode o checklist de self-review (abaixo).
7. ENTREGAR   Publique como artifact ou salve em docs/. HTML é autocontido (tema + export).
```

Comandos úteis: `inspect <tipo> spec.json` (layout calculado), `examples`, `doctor`, `demo <dir>`.

## Escolha do tipo

| Tipo | Use quando | Campos-chave do spec |
|------|-----------|----------------------|
| **architecture** | componentes, serviços, storage, fronteiras, infra/cloud | `components[]` (pos/size absolutos), `boundaries[]`, `connections[]` |
| **workflow** | pipeline, CI/CD, aprovação, runbook, processo com raias | `lanes[]`, `phases[]`, `nodes{lane,col}`, `edges[]`, `mainPath[]` |
| **sequence** | chamadas de API, auth, cache fallback, troca de mensagens | `participants[]`, `messages{from,to,y}`, `activations[]`, `segments[]` |
| **dataflow** | pipeline de dados, ETL, linhagem, fronteira de PII/segredo | `stages[]`, `nodes{stage,row}`, `flows{via,labelAt}` |
| **lifecycle** | máquina de estado, status, retries, estados terminais | `lanes[]`, `states{lane,col,type}`, `transitions[]` |

Tipos de nó semânticos (colorem por categoria): `external, frontend, backend, database, cloud, security, messagebus`. Estados (lifecycle): `start, active, decision, success, waiting, failure`.

## Regras de layout (a guarda existe por isto)

- **Label cabe na caixa.** O validador estima px; se estourar, ele **falha o render** (é feature).
  Regra prática: nó de workflow ~92px ≈ 13 chars; participante de sequence ~86px ≈ 12 chars.
  Detalhe extenso vai para `sublabel` (tem mais folga), não para `label`.
- **Cores por classe, nunca inline.** O tipo do nó define a cor; não pinte à mão.
- **Grid manda.** Em workflow/lifecycle/dataflow, `lane/col/stage/row` posicionam; `via`/`labelAt`
  só afinam arestas. Comece sem afinar e só ajuste se o validador/inspect pedir.
- **Links curtos adjacentes ficam sem label.**

## Self-review (antes de entregar)

- [ ] `validate` e `check` passam (ok:true).
- [ ] Todo label legível e dentro da caixa; sublabels carregam o detalhe.
- [ ] O caminho principal (hot path) lê claro; fluxos secundários são discretos (dashed).
- [ ] Fronteiras de segurança/PII estão marcadas como tal (variant security).
- [ ] `meta.title/subtitle` descrevem o assunto real; os `cards[]` resumem a leitura.

## Output

HTML autocontido: SVG embutido, toggle claro/escuro persistente, export PNG/JPEG/WebP/SVG (até 4×).
Sem dependências externas — abre em qualquer navegador, versionável em `docs/`.

## Referência local (dev-memory)

`examples/devmemory.{architecture,workflow,sequence,dataflow,lifecycle}.json` são specs reais do
hub Dev Memory — bons pontos de partida para diagramas deste ecossistema.
