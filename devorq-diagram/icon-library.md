# Icon Library — Mapeamento Semântico

Referência de ícones por papel funcional. Cada ícone existe em **3 níveis** de fidelidade.

> **Regra de ouro:** ícone existe para **acelerar leitura via scanning**. Se o ícone não acelera o entendimento do nó, não use ícone.

---

## NÍVEIS DE FIDELIDADE

| Nível | Quando usar | Formato |
|---|---|---|
| **L1 — Emoji** | Mermaid, draft rápido, chat | `🔍`, `🎯`, `✅` |
| **L2 — SVG simplificado** | Templates de diagrama em SVG | `<path d="..."/>` inline |
| **L3 — Lucide stroke** | Alta fidelidade, exportação final | Lucide React / Heroicons outline |

---

## CATÁLOGO POR PAPEL

### 🔵 INÍCIO / ORQUESTRAÇÃO

| Significado | L1 Emoji | L2 SVG path | L3 Lucide |
|---|---|---|---|
| Início, planejamento, lista de tarefas | 📋 | clipboard | `clipboard-list` |
| Orquestrador, comando central | 🎛️ | grid + dot | `layout-dashboard` |
| Configuração inicial | ⚙️ | gear | `settings` |

### 🟢 EXECUÇÃO / AGENTE

| Significado | L1 | L3 Lucide |
|---|---|---|
| Agente IA, LLM em ação | 🤖 | `bot` |
| Execução em curso | ▶️ | `play` |
| Processamento | ⚡ | `zap` |
| Tarefa ativa | 🛠️ | `wrench` |

### 🟠 ATENÇÃO / PROBLEMA

| Significado | L1 | L3 Lucide |
|---|---|---|
| Erro, pane, falha detectada | ⚠️ | `alert-triangle` |
| Bug encontrado | 🐛 | `bug` |
| Bloqueio | 🚧 | `octagon-alert` |
| Stop, pause forçado | ⏸️ | `pause-circle` |

### 🟣 SUBPROCESSO / INVESTIGAÇÃO

| Significado | L1 | L3 Lucide |
|---|---|---|
| Investigar, isolar problema | 🔍 | `search` |
| Causa raiz, alvo | 🎯 | `target` |
| Análise profunda | 🔬 | `microscope` |
| Documentação consultada | 📖 / 📚 | `book-open` |
| Referência cruzada | 🔗 | `link-2` |
| Contexto / contexto7 / docs externas | 📄 | `file-text` |

### 🟢 VALIDAÇÃO / DECISÃO POSITIVA

| Significado | L1 | L3 Lucide |
|---|---|---|
| OK, validado, sucesso | ✅ | `check-circle-2` |
| Aprovado, completo | ☑️ | `check-square` |
| Decisão SIM | ✓ | `check` |

### 🟡 REGISTRO / DOCUMENTAÇÃO GERADA

| Significado | L1 | L3 Lucide |
|---|---|---|
| Registrar lição aprendida | 📋 | `notebook-pen` |
| Salvar no histórico | 💾 | `save` |
| Anotar | 📝 | `pencil-line` |
| Lição existente / arquivo | 📁 | `folder` |

### ⚖️ COMPARAÇÃO / DECISÃO

| Significado | L1 | L3 Lucide |
|---|---|---|
| Comparar duas opções | ⚖️ | `scale` |
| Decisão binária (diamante) | ◇ | `diamond` |
| Bifurcação | 🔀 | `git-branch` |

### ✨ ATUALIZAÇÃO / CRIAÇÃO

| Significado | L1 | L3 Lucide |
|---|---|---|
| Criar novo / atualizar skill | ✨ | `sparkles` |
| Adicionar | ➕ | `plus-circle` |
| Editar | ✏️ | `edit-3` |

### 💪 EVOLUÇÃO / IMPACTO

| Significado | L1 | L3 Lucide |
|---|---|---|
| Skill mais forte, capacidade adquirida | 💪 | `dumbbell` |
| Subir de nível | ⬆️ | `trending-up` |
| Ganho de poder | 🚀 | `rocket` |
| Novo superpoder | ⚡ | `zap` |

### 🩵 VERSIONAMENTO / CHANGELOG

| Significado | L1 | L3 Lucide |
|---|---|---|
| Changelog, mudança rastreada | 📝 / 🕓 | `history` |
| Versão | 🏷️ | `tag` |
| Camadas / stack | 🗂️ | `layers` |
| Backup | 💾 | `database-backup` |

### 🔄 CICLO / EVOLUÇÃO CONTÍNUA

| Significado | L1 | L3 Lucide |
|---|---|---|
| Ciclo se repete | 🔄 | `refresh-cw` |
| Loop infinito | ♾️ | `infinity` |
| Iteração | 🔁 | `repeat` |

### 🌐 INFRA / SISTEMA

| Significado | L1 | L3 Lucide |
|---|---|---|
| API | 🌐 | `globe` |
| Banco de dados | 🗄️ | `database` |
| Servidor | 🖥️ | `server` |
| Cloud | ☁️ | `cloud` |
| MCP / connector | 🔌 | `plug` |

### 👥 ATORES / AUDIÊNCIA

| Significado | L1 | L3 Lucide |
|---|---|---|
| Usuário | 👤 | `user` |
| Time | 👥 | `users` |
| Admin | 👨‍💼 | `user-cog` |

### `octagon` (atenção máxima / stop / approval)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linejoin="round">
  <polygon points="7,2 17,2 22,7 22,17 17,22 7,22 2,17 2,7"/>
</g>
```

### `check` (validação simples)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <polyline points="4,10 9,15 20,4"/>
</g>
```

### `x` (fechar / falha)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round">
  <line x1="6" y1="6" x2="18" y2="18"/>
  <line x1="18" y1="6" x2="6" y2="18"/>
</g>
```

### `arrow-right` (conector simples)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <line x1="4" y1="12" x2="20" y2="12"/>
  <polyline points="14,6 20,12 14,18"/>
</g>
```

### `git-branch` (bifurcação)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <line x1="6" y1="3" x2="18" y2="3"/>
  <circle cx="18" cy="3" r="3"/>
  <line x1="6" y1="21" x2="18" y2="21"/>
  <circle cx="6" cy="21" r="3"/>
  <path d="M18 6v12"/>
</g>
```

### `database` (banco de dados / HUB)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <ellipse cx="12" cy="5" rx="9" ry="3"/>
  <path d="M3 5v6c0 1.66 4.03 3 9 3s9-1.34 9-3V5"/>
  <path d="M3 11v6c0 1.66 4.03 3 9 3s9-1.34 9-3v-6"/>
</g>
```

### `plug` (MCP / conexão)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="M12 22v-5"/>
  <path d="M9 8V2"/>
  <path d="M15 8V2"/>
  <path d="M6 12a6 6 0 0 0 12 0"/>
  <circle cx="6" cy="17" r="3"/>
  <circle cx="18" cy="17" r="3"/>
</g>
```

### `user` (ator / usuário)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="12" cy="7" r="4"/>
  <path d="M5 21v-2a7 7 0 0 1 14 0v2"/>
</g>
```

### `users` (time /multi-agente)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="9" cy="7" r="4"/>
  <path d="M3 21v-2a4 4 0 0 1 4-4h4"/>
  <circle cx="17" cy="7" r="3"/>
  <path d="M21 21v-2a3 3 0 0 0-2-2.83"/>
</g>
```

---

## SVG INLINE — EXEMPLOS L2

Use estes paths quando montar templates SVG. Tamanho base 24x24, ajuste com `transform="scale(...)"`.

### `search` (investigação)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round">
  <circle cx="11" cy="11" r="7"/>
  <line x1="21" y1="21" x2="16.5" y2="16.5"/>
</g>
```

### `target` (causa raiz)
```svg
<g stroke="currentColor" stroke-width="2" fill="none">
  <circle cx="12" cy="12" r="10"/>
  <circle cx="12" cy="12" r="6"/>
  <circle cx="12" cy="12" r="2" fill="currentColor"/>
</g>
```

### `check-circle` (validação)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="12" cy="12" r="10"/>
  <path d="M9 12l2 2 4-4"/>
</g>
```

### `alert-triangle` (atenção)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="M12 2 L22 20 L2 20 Z"/>
  <line x1="12" y1="9" x2="12" y2="14"/>
  <circle cx="12" cy="17" r="0.5" fill="currentColor"/>
</g>
```

### `bot` (agente IA)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <rect x="4" y="6" width="16" height="14" rx="2"/>
  <line x1="12" y1="2" x2="12" y2="6"/>
  <circle cx="9" cy="12" r="1" fill="currentColor"/>
  <circle cx="15" cy="12" r="1" fill="currentColor"/>
  <line x1="9" y1="16" x2="15" y2="16"/>
</g>
```

### `book-open` (documentação)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="M2 4h7a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H2z"/>
  <path d="M22 4h-7a3 3 0 0 0-3 3v13a2 2 0 0 1 2-2h8z"/>
</g>
```

### `clipboard-list` (início / lista)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <rect x="6" y="4" width="12" height="18" rx="2"/>
  <rect x="9" y="2" width="6" height="4" rx="1"/>
  <line x1="9" y1="11" x2="15" y2="11"/>
  <line x1="9" y1="15" x2="15" y2="15"/>
</g>
```

### `refresh-cw` (ciclo)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="M3 12a9 9 0 0 1 15-6.7L21 8"/>
  <path d="M21 3v5h-5"/>
  <path d="M21 12a9 9 0 0 1-15 6.7L3 16"/>
  <path d="M3 21v-5h5"/>
</g>
```

### `dumbbell` (evolução / força)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <line x1="6" y1="12" x2="18" y2="12"/>
  <rect x="2" y="9" width="3" height="6" rx="1"/>
  <rect x="19" y="9" width="3" height="6" rx="1"/>
  <rect x="5" y="10" width="2" height="4"/>
  <rect x="17" y="10" width="2" height="4"/>
</g>
```

### `scale` (comparação)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <line x1="12" y1="3" x2="12" y2="21"/>
  <line x1="6" y1="21" x2="18" y2="21"/>
  <path d="M5 9 L8 14 L2 14 Z"/>
  <path d="M19 9 L22 14 L16 14 Z"/>
  <path d="M12 7 L5 9"/>
  <path d="M12 7 L19 9"/>
</g>
```

### `sparkles` (atualização / criação)
```svg
<g stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="M12 3 L13.5 9.5 L20 11 L13.5 12.5 L12 19 L10.5 12.5 L4 11 L10.5 9.5 Z"/>
  <path d="M19 3 L19.5 5 L21 5.5 L19.5 6 L19 8 L18.5 6 L17 5.5 L18.5 5 Z"/>
</g>
```

---

## ANTI-PADRÕES

- ❌ **Ícone sem cor stroke explícita** — usa `currentColor` no SVG, define no `<g>` pai com a cor da paleta
- ❌ **Mais de 1 ícone por nó** — confunde o scanning
- ❌ **Ícones de marca** (logo Slack, GitHub) misturados com ícones funcionais — separe em containers diferentes
- ❌ **Emojis em SVG de alta fidelidade** — usa o L2/L3 path, não emoji renderizado. Emojis (`🔴`, `🟠`, `✅`, `⚠️`, `⛔`) são aceitáveis SOMENTE em:
  - Legenda de cores (onde são lidos como texto, não renderizados como ícone)
  - Outputs markdown/chat (não SVG)
  - Diagramas drafts/Mermaid
- ❌ **Ícone que repete o título** — se o card diz "Documentação" e tem ícone de livro, ok. Se o card diz "Documentação" e tem ícone genérico de check, errado.
- ❌ **Ícone decorativo** — se o ícone não adicionar significado semântico ao nó, remova-o

---

## EXTENSÃO

Quando precisar de um ícone que não está no catálogo:

1. Procure no [Lucide](https://lucide.dev) (~1500 ícones).
2. Confirme que o significado é **semântico** (não decorativo).
3. Adicione no catálogo seguindo o padrão dos níveis L1/L2/L3.
4. Se for um conceito novo (não cobrer pelos papéis existentes), considere se precisa de uma nova **cor semântica** também.
