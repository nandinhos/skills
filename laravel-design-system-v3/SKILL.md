---
name: laravel-design-system
description: >
  Skill especializada em extrair, documentar e instalar design systems para projetos
  Laravel (11/12/13+) com Livewire e Tailwind CSS (suporte nativo a Tailwind v3 e v4).
  Possui detecção dinâmica de versão upstream via Context7 MCP (opcional), gerando tokens
  adaptativos (@theme no Tailwind v4 ou tailwind.config.js no v3), componentes Blade
  tipados e temas para Filament (v4/v5 com heurísticas v4 em scan_filament.py). Use sempre
  para design systems, catálogo de componentes, tokens de design ou integração de UI no
  ecossistema Laravel.
version: 3.2.0
compatibility:
  - Context7 MCP (opcional — consulta a docs oficiais do Laravel, Tailwind CSS e Filament)
  - Stitch MCP (opcional — entrada de telas via stitch_get_screen_code)
  - Tailwind CSS v4 (@theme nativo) e v3
  - Filament v4 (suporte completo) e v5 (heurísticas v4 em scan_filament.py)
  - Antigravity CLI (agy)
  - Claude Code & DSH
---

# Laravel Design System — Extractor, Documenter & Catalog Generator
### TALL Stack · Filament v4/v5 · Tailwind v4/v3 · Catálogo HTML Profissional

A skill opera de forma autônoma e silenciosa: **entrada → validação ágil → entregável pronto**.

**Entregáveis:**
1. `design-system.json` — manifesto canônico de tokens e componentes
2. `inventory.md` — documento técnico com inventário completo
3. `catalog.html` — catálogo visual HTML standalone
4. Componentes Blade + Livewire (ou tema Filament) prontos para uso

---

## ETAPA 0 — Identificação de Entrada & Detecção de Stack

### 0.1 Identificar a Entrada
| Sinal detectado | Entrada |
|---|---|
| Bloco com `## Stitch Instructions` + `Project ID` + `Screens` | **Stitch** *(opcional, requer MCP)* |
| Caminho de diretório Laravel (`/home/...`, `./projeto`, `C:\...`) | **Local** |
| Arquivo `design-system.json` mencionado ou anexado | **Instalação direta** → Seção 7 |
| Nenhum caminho, apenas contexto de projeto atual | **Projeto Atual** → usar `cwd` |

### 0.2 Detecção Dinâmica de Stack
Inspecione os manifests do projeto antes de processar tokens ou componentes:
1. **Laravel (`composer.json` / `composer.lock`):** detecta 10/11/12/13+. Se **Context7 MCP** estiver disponível *(opcional)*, consulte para validar convenções de registro de componentes e Vite.
2. **Tailwind CSS (`package.json` & `resources/css/app.css`):**
   - **v4** (`"tailwindcss": "^4.x"` ou `@import "tailwindcss";`): NÃO criar nem editar `tailwind.config.js`; injetar tokens em `@theme` no CSS.
   - **v3** (`tailwind.config.js` presente): injetar tokens em `theme.extend`.
3. **Filament:** detecta `filament/filament` (^3.x, ^4.x ou ^5.x) para direcionar para Filament ou Híbrido.

---

## ETAPA 1 — Qualificação de Destino (Ponytail Mode)

> Se o destino já for evidente (ex.: Filament no `composer.json` ou pedido explícito), **assuma o destino, registre a inferência e execute** sem perguntas burocráticas.

Havendo ambiguidade real, pergunte apenas o destino:
- `[A]` **TALL Stack** (Blade + Livewire + Tailwind para páginas públicas)
- `[B]` **Painel Filament** (CSS hooks `.fi-*`, tema e `PanelProvider`)
- `[C]` **Híbrido** (tokens compartilhados entre público e painel)

Complementos mínimos se não inferíveis:
- **A:** projeto existente (`<caminho>`) vs. novo; extrair vs. criar do zero; dark mode (S/N).
- **B:** projeto existente vs. novo; pacotes Filament em uso (`filament`, `tables`, `forms`/`schemas`, `actions`, `notifications`, `widgets`, `infolists`); ID do painel (padrão `admin`); dark mode (S/N/Sistema).
- **C:** combine A + B.

Confirme em bloco único (Destino, Projeto, Modo, Dark mode) antes de executar.

---

## ETAPA 2 — Processamento Silencioso

Use um diretório temporário parametrizável e remova-o ao final:

```bash
DS_WORKDIR="$(mktemp -d "${TMPDIR:-/tmp}/ds-work.XXXXXX")"
trap 'rm -rf "$DS_WORKDIR"' EXIT
```

### 2.1 Entrada Stitch *(opcional — requer Stitch MCP)*
Salve as telas retornadas por `stitch_get_screen_code` em `"$DS_WORKDIR/screens/<slug>/"` e execute:

```bash
python3 scripts/analyze_stitch_screens.py \
  --screens-dir "$DS_WORKDIR/screens" \
  --project-title "<título>" \
  --output "$DS_WORKDIR/extracted.json"
```

### 2.2 Entrada Projeto Local / Atual

```bash
python3 scripts/extract_tokens.py   --project-root <caminho> --output "$DS_WORKDIR/tokens.json"
python3 scripts/scan_components.py  --views-dir <caminho>/resources/views --output "$DS_WORKDIR/components.json"
python3 scripts/scan_livewire.py    --livewire-dir <caminho>/app/Livewire --output "$DS_WORKDIR/livewire.json"

# Se Filament detectado no composer.json:
python3 scripts/scan_filament.py    --project-root <caminho> --output "$DS_WORKDIR/filament.json"

python3 scripts/generate_catalog.py \
  --tokens "$DS_WORKDIR/tokens.json" \
  --components "$DS_WORKDIR/components.json" \
  --livewire "$DS_WORKDIR/livewire.json" \
  --output "$DS_WORKDIR/catalog.html"
```

### 2.3 Roteamento por destino
- Destino A → Seção 4 (TALL Stack)
- Destino B → Seção 5 (Filament v4/v5)
- Destino C → Seções 4 + 5 + Seção 6 (Híbrido)

---

## ETAPA 3 — Entrega ao Usuário

Informe os caminhos gerados (`docs/design-system/inventory.md`, `catalog.html`, `design-system.json`) com contagens reais (`<N>` componentes, tokens, pacotes) e ofereça: `[1]` Salvar artefatos, `[2]` Aplicar no projeto, `[3]` Preview de `catalog.html`, `[4]` Preview de `inventory.md`, `[5]` Refazer.

---

## SEÇÃO 4 — Geração TALL Stack

### 4.1 Estrutura de artefatos

```
docs/design-system/
├── inventory.md              ← Documento técnico (Seção 10)
├── catalog.html              ← Catálogo visual HTML (Seção 11)
├── design-system.json        ← Manifesto de tokens + componentes
├── usage-guide.md            ← Guia de uso (Seção 12)
└── components/               ← layout/, forms/, feedback/, navigation/, data/, actions/, overlays/
```

*(Em Tailwind v3, incluir `tailwind.config.js`; em v4, usar bloco `@theme`.)*

### 4.2–4.4 Padrões de Componentes Blade (button, badge, modal)
Não duplique templates aqui. Use as referências canônicas:
- [tall-ui-patterns.md](references/tall-ui-patterns.md) → paleta, utilitários `@utility`, variantes visuais e inventário (`button`, `badge`, `modal`, `card`, `stat-card`, `form/*`, `table/*`, `toast`).
- [laravel-component-patterns.md](references/laravel-component-patterns.md) → anatomia `@props()`, categorização e interações Alpine.js + Livewire 4.

---

## SEÇÃO 5 — Geração Filament v4/v5

### 5.1 Diferenças críticas & compatibilidade
- **CSS hooks semânticos:** `.fi-btn`, `.fi-sidebar`, `.fi-topbar`, `.fi-page`, `.fi-section`, `.fi-card`, `.fi-modal`, `.fi-table`, `.fi-form`, `.fi-nav-item`.
- **Tailwind v4:** `@import 'tailwindcss'` + custom properties em `:root` + `->viteTheme()`.
- **Schemas:** unificam Forms e Infolists. **NÃO gere** componentes `x-*` Blade para o interior do painel.
- **Compatibilidade v4/v5:** `scan_filament.py` detecta versões via `composer.json`/`composer.lock` (fallback `^4.0`) e usa heurísticas de estrutura v4 (`Schemas/`, `Tables/`).

### 5.2 Artefatos gerados

```
docs/design-system/filament/
├── inventory.md
├── filament-theme.css
├── filament-tokens.css
└── app/Providers/Filament/<PanelId>PanelProvider.php
```

### 5.3–5.4 Tema CSS Filament e `PanelProvider`
Use [filament-v4-patterns.md](references/filament-v4-patterns.md) para os templates completos de `filament-theme.css`, tokens `:root`, `.dark` hooks e `<PanelId>PanelProvider.php`.

### 5.5 Pós-geração Filament
Execute: `npm run build && php artisan filament:assets && php artisan view:clear`

---

## SEÇÃO 6 — Geração Híbrida (TALL + Filament)

```
docs/design-system/
├── shared/    → tokens.json, design-tokens.css
├── tall/      → resources/css/app.css, resources/views/components/
├── filament/  → resources/css/filament-theme.css, app/Providers/Filament/<PanelId>PanelProvider.php
├── inventory.md
└── catalog.html  (apenas TALL)
```

---

## SEÇÃO 7 — Instalação por Destino

```bash
# TALL Stack (pós: npm run build && php artisan view:clear)
python3 scripts/install_design_system.py \
  --manifest docs/design-system/design-system.json --target <projeto> --mode tall

# Filament v4/v5
python3 scripts/install_design_system.py \
  --manifest docs/design-system/design-system.json --target <projeto> --mode filament --panel-id <id>
```

---

## SEÇÃO 8 — Scanner Filament (`scan_filament.py`)

```bash
python3 scripts/scan_filament.py --project-root <caminho> --output "$DS_WORKDIR/filament.json"
```

Detecta: Resources, Pages, Widgets, PanelProviders, temas CSS e pacotes instalados (heurísticas v4; fallback `^4.0`).

---

## SEÇÃO 9 — Referências Internas

- [design-token-schema.md](references/design-token-schema.md) — Schema JSON de tokens
- [laravel-component-patterns.md](references/laravel-component-patterns.md) — Padrões Blade/Livewire/Alpine
- [tailwind-extraction-guide.md](references/tailwind-extraction-guide.md) — Extração Tailwind v3/v4
- [stitch-code-analysis.md](references/stitch-code-analysis.md) — Análise HTML/CSS do Stitch *(opcional)*
- [stitch-integration.md](references/stitch-integration.md) — Integração Stitch MCP *(opcional)*
- [filament-v4-patterns.md](references/filament-v4-patterns.md) — CSS hooks, PanelProvider, Schemas v4/v5
- [tall-ui-patterns.md](references/tall-ui-patterns.md) — Padrões visuais TALL
- [inventory-template.md](references/inventory-template.md) — Template de `inventory.md`
- [usage-guide-template.md](references/usage-guide-template.md) — Template de `usage-guide.md`

---

## SEÇÃO 10 — Documento Técnico (`inventory.md`)

Template completo movido para [inventory-template.md](references/inventory-template.md) (Sumário Executivo, Tokens, Componentes por categoria, Livewire, Padrões arquiteturais, Layout System e Guia rápido).

---

## SEÇÃO 11 — Catálogo Visual HTML (`catalog.html`)

Gerado exclusivamente por `scripts/generate_catalog.py` — função `build_catalog` ([generate_catalog.py](scripts/generate_catalog.py#L278-L537)). Não duplique HTML neste documento.

Recursos garantidos pelo script: standalone sem servidor, Tailwind CSS + Alpine.js via CDN, dark mode persistido em `localStorage`, navegação lateral sticky, busca em tempo real, swatches clicáveis (copiar HEX), abas Props/Código/Variantes e seções Livewire.

---

## SEÇÃO 12 — Guia de Uso (`usage-guide.md`)

Template completo movido para [usage-guide-template.md](references/usage-guide-template.md) (instalação, convenções de nomenclatura, 5 padrões comuns e autorização com Gates).

---

## SEÇÃO 13 — Checklist de Qualidade

- [ ] `inventory.md` documenta todos os componentes e props
- [ ] `catalog.html` gerado por `scripts/generate_catalog.py` abre standalone no browser
- [ ] Dark mode toggle (`localStorage`) e busca Alpine ativos no catálogo
- [ ] Swatches com HEX + CSS var + uso; exemplos Blade e variantes visíveis
- [ ] `design-system.json` com tokens, caminhos e metadados; footer com projeto + data
- [ ] Navegação lateral linka cada componente e seção Livewire
