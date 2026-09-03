---
name: laravel-design-system
description: >
  Skill especializada em extrair, documentar e instalar design systems para projetos
  Laravel (11/12/13+) com Livewire e Tailwind CSS (suporte nativo a Tailwind v3 e v4).
  Possui detecção dinâmica de versão upstream via Context7 MCP, gerando tokens adaptativos
  (@theme no Tailwind v4 ou tailwind.config.js no v3), componentes Blade tipados e
  temas para Filament (v4 e v5). Use sempre para design systems, catálogo de componentes,
  tokens de design ou integração de UI no ecossistema Laravel.
version: 3.1.0
compatibility:
  - Context7 MCP (consulta a docs oficiais do Laravel, Tailwind CSS e Filament)
  - Tailwind CSS v4 (@theme nativo) e v3
  - Filament v4 e v5
  - Antigravity CLI (agy)
  - Claude Code & DSH
---

# Laravel Design System — Extractor, Documenter & Catalog Generator
### TALL Stack · Filament v4/v5 · Tailwind v4/v3 · Catálogo HTML Profissional

O usuário nunca vê a complexidade interna. A skill opera de forma autônoma e silenciosa.
O que ele vê: **entrada → validação ágil → entregável pronto**.

**Entregáveis sempre gerados:**
1. `design-system.json` — manifesto canônico de tokens e componentes
2. `inventory.md` — documento técnico com inventário completo
3. `catalog.html` — catálogo visual HTML standalone profissional
4. Componentes Blade + Livewire prontos para usar com injeção de tokens

---

## ETAPA 0 — Identificação de Entrada & Detecção Dinâmica de Stack (Context7 MCP)

### 0.1 Identificar a Entrada (silencioso)
| Sinal detectado | Entrada |
|---|---|
| Bloco com `## Stitch Instructions` + `Project ID` + `Screens` | **Stitch** |
| Caminho de diretório Laravel (`/home/...`, `./projeto`, `C:\...`) | **Local** |
| Arquivo `design-system.json` mencionado ou anexado | **Instalação direta** → Seção 7 |
| Nenhum caminho, apenas contexto de projeto atual | **Projeto Atual** → usar cwd |

### 0.2 Detecção Dinâmica de Stack & Validação Upstream
Antes de processar tokens ou componentes, a skill DEVE inspecionar os manifests do projeto:

1. **Versão do Laravel (`composer.json` / `composer.lock`):**
   - Detecta se é Laravel 10, 11, 12 ou 13+.
   - Se houver versão recente, consulta o **Context7 MCP** para validar convenções de component registration e Vite plugins.
2. **Versão do Tailwind CSS (`package.json` & `resources/css/app.css`):**
   - **Tailwind v4 Detectado** (`"tailwindcss": "^4.x"` ou `@import "tailwindcss";` no CSS):
     - **Regra:** NÃO criar nem editar `tailwind.config.js`.
     - Injetar tokens diretamente no bloco `@theme` em `resources/css/app.css` (ou `design-tokens.css`).
   - **Tailwind v3 Detectado** (`tailwind.config.js` presente):
     - Injetar tokens em `theme.extend` dentro do `tailwind.config.js`.
3. **Presença do Filament:**
   - Detecta `filament/filament` (^3.x, ^4.x ou ^5.x) para direcionar automaticamente o destino para Filament ou Híbrido.

---

## ETAPA 1 — Qualificação de Destino (Ágil & Ponytail Mode)

> **Regra Ponytail:** Se o destino já for evidente (ex: Filament está no `composer.json`, ou o usuário pediu "design system para o site público"), **NÃO faça perguntas burocráticas**. Assuma o destino, registre a inferência e execute.

Se houver ambiguidade real, faça apenas a pergunta essencial:

```
**Qual é o destino do design system?**
[A] 🎨 TALL Stack (Blade + Livewire + Tailwind para páginas públicas)
[B] ⚙️  Painel Filament (CSS hooks .fi-*, tema e PanelProvider)
[C] 🔀 Híbrido (Tokens compartilhados entre público e painel)
```

### 1.2 Perguntas complementares

**Se A (TALL Stack):**
```
1. Já existe um projeto Laravel com Livewire instalado?
   [S] Sim — qual o caminho?  [N] Não, é um projeto novo

2. Quer extrair de um projeto existente OU criar do zero?
   [E] Extrair  [C] Criar do zero com padrões TALL recomendados

3. Precisa de suporte a dark mode?
   [S] Sim   [N] Não
```

**Se B (Filament v4):**
```
1. Filament já está instalado no projeto?
   [S] Sim — qual o caminho?  [N] Não, instalação limpa

2. Quais pacotes Filament estão em uso?
   [ ] filament/filament   [ ] filament/tables
   [ ] filament/forms / filament/schemas
   [ ] filament/actions    [ ] filament/notifications
   [ ] filament/widgets    [ ] filament/infolists

3. ID do painel (padrão: admin): ___

4. Dark mode?   [S] Sim   [N] Não   [Sistema] OS preference
```

**Se C (Híbrido):** combine perguntas A + B.

### 1.3 Confirmação

```
📋 Configuração:
  Destino:    [TALL Stack / Filament v4 / Híbrido]
  Projeto:    [existente em <caminho> / novo / projeto atual]
  Modo:       [extrair / criar do zero]
  Dark mode:  [sim / não]

Posso prosseguir? [S] Sim   [N] Ajustar
```

---

## ETAPA 2 — Processamento Silencioso

Após confirmação, execute em `/tmp/ds-work-<timestamp>/`.
**Não mostre progresso ao usuário.** Delete a pasta ao final.

### 2.1 Entrada Stitch

```python
# Para cada screen: USE MCP TOOL stitch_get_screen_code
# Salvar em /tmp/ds-work-<ts>/screens/<slug>/
python3 scripts/analyze_stitch_screens.py \
  --screens-dir /tmp/ds-work-<ts>/screens \
  --project-title "<título>" \
  --output /tmp/ds-work-<ts>/extracted.json
```

### 2.2 Entrada Projeto Local / Atual

```bash
# 1. Extrair tokens CSS/Tailwind
python3 scripts/extract_tokens.py \
  --project-root <caminho> \
  --output /tmp/.../tokens.json

# 2. Escanear componentes Blade
python3 scripts/scan_components.py \
  --views-dir <caminho>/resources/views \
  --output /tmp/.../components.json

# 3. Escanear componentes Livewire
python3 scripts/scan_livewire.py \
  --livewire-dir <caminho>/app/Livewire \
  --output /tmp/.../livewire.json

# 4. Se Filament detectado no composer.json:
python3 scripts/scan_filament.py \
  --project-root <caminho> \
  --output /tmp/.../filament.json

# 5. Gerar catálogo HTML profissional
python3 scripts/generate_catalog.py \
  --tokens     /tmp/.../tokens.json \
  --components /tmp/.../components.json \
  --livewire   /tmp/.../livewire.json \
  --output     /tmp/.../catalog.html
```

### 2.3 Roteamento por destino

→ Destino A: Seção 4 (TALL Stack completo)
→ Destino B: Seção 5 (Filament v4)
→ Destino C: Seções 4 + 5 + tokens compartilhados (Seção 6)

---

## ETAPA 3 — Entrega ao Usuário

```
✅ Design system [destino] gerado!

📄 Documento técnico: docs/design-system/inventory.md
   → <N> componentes documentados com props, slots e exemplos
   → Tokens de design catalogados

🎨 Catálogo visual: docs/design-system/catalog.html
   → Abrir no browser (sem servidor necessário)
   → Dark mode nativo · Busca de componentes

📦 Pacote instalável: docs/design-system/design-system.json
   → Pronto para instalar em outros projetos

O que deseja fazer?
[1] 💾 Salvar todos os artefatos
[2] 🚀 Aplicar componentes no projeto agora
[3] 👀 Ver o catálogo (preview do catalog.html)
[4] 📄 Ver o documento técnico (preview do inventory.md)
[5] 🔄 Refazer com configuração diferente
```

---

## SEÇÃO 4 — Geração TALL Stack

### 4.1 Estrutura de artefatos

```
docs/design-system/
├── inventory.md              ← Documento técnico (Seção 10)
├── catalog.html              ← Catálogo visual profissional (Seção 11)
├── design-system.json        ← Manifesto de tokens + componentes
├── tailwind.config.js        ← Configuração Tailwind com tokens
├── usage-guide.md            ← Guia de uso e convenções
│
└── components/               ← Componentes Blade prontos
    ├── layout/    → app-shell, sidebar, navbar, footer, page-header
    ├── forms/     → input, select, textarea, checkbox, radio, switch, toggle
    ├── feedback/  → alert, toast, badge, spinner, skeleton, empty-state
    ├── navigation/→ breadcrumb, tabs, pagination, dropdown, stepper
    ├── data/      → table, card, stat-card, list-item, key-value
    ├── actions/   → button, icon-button, button-group, link
    └── overlays/  → modal, slide-over, tooltip, confirm-dialog
```

### 4.2 Padrão de componente Blade gerado (convenções do projeto)

```php
{{-- resources/views/components/actions/button.blade.php --}}
@props([
    'variant' => 'primary',   // primary|secondary|ghost|danger
    'size'    => 'md',        // xs|sm|md|lg
    'disabled'=> false,
    'icon'    => null,
    'type'    => 'button',
])
@php
$variantClasses = match($variant) {
    'primary'   => 'bg-primary text-dark font-semibold hover:brightness-95 shadow-lg shadow-primary/20',
    'secondary' => 'bg-white border border-zinc-200 text-zinc-700 hover:bg-zinc-50',
    'ghost'     => 'bg-transparent text-zinc-600 hover:bg-zinc-100',
    'danger'    => 'bg-red-500 text-white hover:bg-red-600 shadow-lg shadow-red-200/50',
    default     => 'bg-primary text-dark font-semibold hover:brightness-95',
};
$sizeClasses = match($size) {
    'xs' => 'px-3 py-1 text-xs rounded-full',
    'sm' => 'px-4 py-1.5 text-sm rounded-full',
    'md' => 'px-6 py-2.5 text-sm rounded-full',
    'lg' => 'px-8 py-3 text-base rounded-full',
    default => 'px-6 py-2.5 text-sm rounded-full',
};
@endphp
<button
    type="{{ $type }}"
    {{ $attributes->class([
        'inline-flex items-center justify-center gap-2 font-medium transition',
        'disabled:opacity-50 disabled:cursor-not-allowed',
        $variantClasses, $sizeClasses,
    ]) }}
    @disabled($disabled)>
    @if($icon) <x-icon :name="$icon" class="size-4" /> @endif
    {{ $slot }}
</button>
```

### 4.3 Padrão de Badge gerado

```php
{{-- resources/views/components/feedback/badge.blade.php --}}
@props([
    'color'   => 'zinc',   // zinc|brand|green|blue|orange|red|yellow|purple|teal
    'variant' => 'flat',   // flat|outline|glow
    'size'    => 'md',     // xs|sm|md
])
@php
$colors = [
    'zinc'   => 'bg-zinc-100 text-zinc-700 ring-zinc-200 dark:bg-zinc-800 dark:text-zinc-300',
    'brand'  => 'bg-brand/10 text-brand ring-brand/20',
    'green'  => 'bg-emerald-100 text-emerald-800 ring-emerald-200',
    'blue'   => 'bg-blue-50 text-blue-700 ring-blue-200',
    'orange' => 'bg-orange-50 text-orange-700 ring-orange-200',
    'red'    => 'bg-red-50 text-red-700 ring-red-200',
    'yellow' => 'bg-amber-50 text-amber-800 ring-amber-200',
    'purple' => 'bg-purple-50 text-purple-700 ring-purple-200',
    'teal'   => 'bg-teal-50 text-teal-700 ring-teal-200',
];
$sizes = ['xs' => 'px-1.5 py-0.5 text-[10px]', 'sm' => 'px-2 py-0.5 text-[11px]', 'md' => 'px-2.5 py-1 text-xs'];
@endphp
<span {{ $attributes->merge(['class' => "inline-flex items-center font-bold uppercase tracking-wider rounded-lg ring-1 {$colors[$color]} {$sizes[$size]}"]) }}>
    {{ $slot }}
</span>
```

### 4.4 Padrão de Modal gerado

```php
{{-- resources/views/components/overlays/modal.blade.php --}}
@props(['name', 'maxWidth' => '2xl', 'title' => null])
@php
$maxWidthClass = ['xs' => 'sm:max-w-xs', 'sm' => 'sm:max-w-sm', 'md' => 'sm:max-w-md',
    'lg' => 'sm:max-w-lg', 'xl' => 'sm:max-w-xl', '2xl' => 'sm:max-w-2xl',
    '3xl' => 'sm:max-w-3xl', '4xl' => 'sm:max-w-4xl'][$maxWidth] ?? 'sm:max-w-2xl';
@endphp
<div
    x-data="{ show: @entangle($attributes->wire('model')).live ?? false }"
    @modal-show.window="if ($event.detail.name === '{{ $name }}') show = true"
    @modal-close.window="if ($event.detail.name === '{{ $name }}') show = false"
    @keydown.escape.window="show = false">
    <template x-teleport="body">
        <div x-show="show" class="fixed inset-0 z-[999] overflow-y-auto px-4 py-6 flex items-center justify-center" x-cloak>
            <div x-show="show" @click="show = false"
                 x-transition:enter="ease-out duration-300" x-transition:enter-start="opacity-0" x-transition:enter-end="opacity-100"
                 x-transition:leave="ease-in duration-200" x-transition:leave-start="opacity-100" x-transition:leave-end="opacity-0"
                 class="fixed inset-0 bg-zinc-950/60 backdrop-blur-sm"></div>
            <div x-show="show" class="{{ $maxWidthClass }} w-full z-[1000] rounded-3xl bg-white dark:bg-zinc-950 border border-zinc-200 dark:border-zinc-800 shadow-2xl"
                 x-transition:enter="ease-out duration-300" x-transition:enter-start="opacity-0 scale-95" x-transition:enter-end="opacity-100 scale-100"
                 x-transition:leave="ease-in duration-200" x-transition:leave-start="opacity-100 scale-100" x-transition:leave-end="opacity-0 scale-95">
                <div class="relative p-6">
                    @if($title)
                        <h2 class="text-sm font-bold text-zinc-900 dark:text-zinc-100 uppercase tracking-widest mb-4">{{ $title }}</h2>
                    @endif
                    <button @click="show = false" class="absolute top-4 right-4 text-zinc-400 hover:text-zinc-600 dark:hover:text-zinc-200 transition-colors">
                        <x-icon name="x-mark" class="size-5" />
                    </button>
                    {{ $slot }}
                </div>
            </div>
        </div>
    </template>
</div>
```

---

## SEÇÃO 5 — Geração Filament v4

### 5.1 Diferenças críticas do Filament v4

- **CSS hooks semânticos**: `.fi-btn`, `.fi-sidebar`, `.fi-topbar`, `.fi-page`,
  `.fi-section`, `.fi-card`, `.fi-modal`, `.fi-table`, `.fi-form`, `.fi-nav-item`
- **Tailwind v4**: usa `@import 'tailwindcss'` (não `tailwind.config.js`)
- **Tokens via CSS custom properties** em `:root`
- **PanelProvider** com `->viteTheme()` para carregar o tema
- **Schemas** unificam Forms e Infolists (novo no v4)
- **NÃO gere** componentes `x-*` Blade para o interior do painel

### 5.2 Artefatos gerados

```
docs/design-system/filament/
├── inventory.md              ← Documento técnico (Resources, Widgets, Pages)
├── filament-theme.css        ← Tema completo (importar via viteTheme)
├── filament-tokens.css       ← Tokens CSS para o painel
└── app/Providers/Filament/
    └── <PanelId>PanelProvider.php
```

### 5.3 CSS de tema Filament

```css
/* resources/css/filament-theme.css */
@import 'tailwindcss';
@import '../../vendor/filament/support/resources/css/index.css';
@import '../../vendor/filament/actions/resources/css/index.css';
@import '../../vendor/filament/forms/resources/css/index.css';
@import '../../vendor/filament/schemas/resources/css/index.css';
@import '../../vendor/filament/tables/resources/css/index.css';
@import '../../vendor/filament/notifications/resources/css/index.css';
@import '../../vendor/filament/widgets/resources/css/index.css';
@import '../../vendor/filament/infolists/resources/css/index.css';

@variant dark (&:where(.dark, .dark *));

:root {
    --color-primary-50:  <extraído>;
    --color-primary-500: <extraído>;
    --color-primary-600: <extraído>;
    --color-primary-700: <extraído>;
    --color-neutral-50:  <extraído>;
    --color-neutral-900: <extraído>;
    --font-family-sans: '<fonte>', ui-sans-serif, system-ui;
}

.fi-sidebar { background-color: var(--color-neutral-50); border-right: 1px solid var(--color-neutral-200); }
.fi-topbar  { background-color: var(--color-neutral-50); border-bottom: 1px solid var(--color-neutral-200); }
.fi-btn     { @apply rounded-full font-medium transition; }
.fi-section { @apply rounded-3xl border border-zinc-200 shadow-sm; }
.fi-card    { @apply rounded-3xl border border-zinc-200 shadow-sm bg-white; }

.dark .fi-sidebar { background-color: var(--color-neutral-900); }
.dark .fi-card    { @apply bg-zinc-800 border-zinc-700; }
```

### 5.4 PanelProvider gerado

```php
<?php
namespace App\Providers\Filament;

use Filament\Panel;
use Filament\PanelProvider;
use Filament\Enums\ThemeMode;

class <PanelId>PanelProvider extends PanelProvider
{
    public function panel(Panel $panel): Panel
    {
        return $panel
            ->id('<panel_id>')
            ->path('<panel_path>')
            ->default()
            ->viteTheme('resources/css/filament-theme.css')
            ->defaultThemeMode(ThemeMode::<Light|Dark|System>)
            ->login()
            ->resources([/* detectados */])
            ->pages([/* detectadas */])
            ->widgets([/* detectados */])
            ->databaseNotifications();
    }
}
```

### 5.5 Mensagem de entrega Filament v4

```
✅ Design system Filament v4 gerado!
⚙️  PanelProvider configurado para painel "<id>"
🪝 CSS Hooks: .fi-sidebar .fi-topbar .fi-btn .fi-section .fi-card .fi-modal + dark mode
📦 <N> Resources · <M> Pages · <K> Widgets detectados
Próximo: npm run build && php artisan filament:assets && php artisan view:clear
```

---

## SEÇÃO 6 — Geração Híbrida (TALL + Filament)

```
docs/design-system/
├── shared/
│   ├── tokens.json           ← Fonte única de tokens
│   └── design-tokens.css     ← Custom properties compartilhadas
├── tall/
│   └── resources/css/app.css
│   └── resources/views/components/
├── filament/
│   └── resources/css/filament-theme.css
│   └── app/Providers/Filament/<PanelId>PanelProvider.php
└── inventory.md              ← Documento técnico unificado
└── catalog.html              ← Catálogo visual (apenas TALL)
```

---

## SEÇÃO 7 — Instalação por Destino

### 7.1 TALL Stack

```bash
python3 scripts/install_design_system.py \
  --manifest docs/design-system/design-system.json \
  --target   <projeto> \
  --mode     tall
```

O script faz:
1. Merge `tailwind.config.js` (deep merge, preserva existente)
2. Copia componentes Blade → `resources/views/components/`
3. Copia componentes Livewire → `app/Livewire/Components/`
4. Adiciona imports em `resources/css/app.css`

Pós-instalação: `npm run build && php artisan view:clear`

### 7.2 Filament v4

```bash
python3 scripts/install_design_system.py \
  --manifest docs/design-system/design-system.json \
  --target   <projeto> \
  --mode     filament \
  --panel-id <id>
```

---

## SEÇÃO 8 — Scanner Filament (scan_filament.py)

```bash
python3 scripts/scan_filament.py --project-root <caminho> --output filament.json
```

Detecta: Resources · Pages · Widgets · PanelProviders · temas CSS · pacotes instalados

---

## SEÇÃO 9 — Referências Internas

Leia quando necessário:
- `references/design-token-schema.md` → Schema JSON de tokens
- `references/laravel-component-patterns.md` → Padrões Blade/Livewire/Alpine
- `references/tailwind-extraction-guide.md` → Extração Tailwind v3/v4
- `references/stitch-code-analysis.md` → Análise HTML/CSS do Stitch
- `references/filament-v4-patterns.md` → CSS hooks, PanelProvider, Schemas v4
- `references/tall-ui-patterns.md` → Padrões visuais TALL do projeto de referência

---

## SEÇÃO 10 — Documento Técnico (inventory.md)

### 10.1 Estrutura obrigatória do documento

```markdown
# Design System — Inventário Técnico
> Projeto: {nome} | Gerado em: {data} | Stack: TALL (Laravel {v} + Livewire {v})

## Sumário Executivo

| Métrica | Valor |
|---------|-------|
| Componentes Blade | {N} |
| Componentes Livewire | {M} |
| Tokens de design | {T} |
| Categorias | {K} |
| Dark mode | sim / não |

Stack: Tailwind CSS v4 · Alpine.js · Livewire 4 · Laravel 12

---

## 1. Tokens de Design

### 1.1 Paleta de Cores

| Token | Valor | Uso |
|-------|-------|-----|
| `--color-primary` | `#B2F142` | Ação principal, CTAs |
| `--color-dark`    | `#0D0D0D` | Texto sobre primary |
| `--color-sidebar` | `var(--color-dark)` | Background sidebar |

### 1.2 Tipografia

| Token | Valor | Uso |
|-------|-------|-----|
| `--font-sans` | `'Inter', ui-sans-serif` | Fonte base |

### 1.3 Radius Tokens

| Token | Valor |
|-------|-------|
| `--radius-2xl` | `1rem` |
| `--radius-3xl` | `1.5rem` |

### 1.4 Utilitários CSS (@utility)

| Classe | Descrição |
|--------|-----------|
| `.text-neon` | Texto com glow neon usando cor primary |
| `.neon-glow` | Box-shadow com halo neon |
| `.neon-border` | Borda neon com box-shadow |

---

## 2. Componentes por Categoria

### 2.1 Actions

#### Button · `<x-button>`
**Arquivo:** `resources/views/components/tall-ui/button.blade.php`
**Descrição:** Botão de ação com variantes, suporte a ícone, e estados.

**Props:**

| Prop | Tipo | Padrão | Valores |
|------|------|--------|---------|
| `variant` | string | `'primary'` | `primary` · `secondary` · `danger` · `icon` |
| `icon` | string\|null | `null` | Nome do ícone (Phosphor / Heroicon) |

**Slots:** `$slot` — conteúdo do botão

**Exemplos:**
```blade
<x-button>Salvar</x-button>
<x-button variant="secondary" icon="pencil">Editar</x-button>
<x-button variant="danger" wire:click="delete">Excluir</x-button>
```

**Variantes visuais:**
- `primary` — bg-primary, text-dark, rounded-full, shadow lime
- `secondary` — bg-white, border zinc-200, hover bg-zinc-50
- `danger` — bg-red-500, text-white, shadow red
- `icon` — círculo 40x40px, border zinc-200

---

[... continua para cada componente ...]
```

### 10.2 Seções do documento — gerar nesta ordem

1. **Sumário Executivo** — tabela de métricas + stack
2. **Tokens de Design** — cores, tipografia, radius, utilitários CSS
3. **Componentes por categoria** — cada um com props, slots, exemplos, variantes
4. **Componentes Livewire** — props públicas, actions, events, wire: directives
5. **Padrões arquiteturais** — como componentes são usados juntos
6. **Layout System** — app-shell, sidebar, navbar, auth layouts
7. **Guia rápido** — os 5 padrões mais comuns com código

### 10.3 Documentação de componente Livewire

```markdown
### Contracts Index · `<livewire:contracts.index />`
**Arquivo:** `resources/views/components/contracts/⚡index.blade.php`
**Tipo:** Single-File Livewire Component (VOLT)
**Descrição:** Listagem com filtros, paginação e ações inline.

**Propriedades públicas:**

| Propriedade | Tipo | Padrão | Descrição |
|-------------|------|--------|-----------|
| `search` | string | `''` | Termo de busca |
| `perPage` | int | `15` | Itens por página |

**Actions:**

| Action | Parâmetros | Descrição |
|--------|------------|-----------|
| `delete($id)` | `int $id` | Remove contrato |
| `updatedSearch()` | — | Reseta paginação |

**Eventos emitidos:** `contract-saved`, `contract-deleted`
**Autorização:** Gate `manage-contracts` (roles: ADMIN, RECEIVABLES)

**Exemplo:**
```blade
<livewire:contracts.index />
```
```

---

## SEÇÃO 11 — Catálogo Visual HTML Profissional (catalog.html)

### 11.1 Características obrigatórias

- **Standalone**: funciona abrindo direto no browser sem servidor
- **Tailwind via CDN**: `https://cdn.tailwindcss.com?plugins=forms,typography`
- **Alpine.js via CDN**: `https://cdn.jsdelivr.net/npm/alpinejs@3/dist/cdn.min.js`
- **Dark mode nativo**: toggle no header, persiste em `localStorage`
- **Navegação lateral sticky**: categorias com links âncora
- **Busca em tempo real**: filtra seções de componentes por nome (Alpine.js)
- **Exemplos ao vivo**: componentes renderizados com Tailwind CDN (sem PHP)
- **Código expansível**: snippet Blade com botão "Copiar"
- **Swatches de cor**: clique = copiar HEX para clipboard
- **Responsivo**: sidebar colapsa em mobile

### 11.2 Estrutura HTML — gerar EXATAMENTE esta estrutura

```html
<!DOCTYPE html>
<html lang="pt-BR" x-data="{ dark: localStorage.getItem('ds-theme') === 'dark' }"
      :class="{ 'dark': dark }" class="scroll-smooth">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{PROJECT_NAME} — Design System</title>
  <script src="https://cdn.tailwindcss.com?plugins=forms,typography"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/alpinejs@3/dist/cdn.min.js"></script>
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          colors: {
            primary: '{PRIMARY_HEX}',
            dark:    '{DARK_HEX}',
            brand:   '{BRAND_HEX}',
          },
          fontFamily: { sans: ['{FONT_NAME}', 'ui-sans-serif', 'system-ui'] },
          borderRadius: { '3xl': '1.5rem', '4xl': '2rem' }
        }
      }
    }
  </script>
  <style>
    [x-cloak] { display: none !important; }
    .ds-nav::-webkit-scrollbar { width: 4px; }
    .ds-nav::-webkit-scrollbar-thumb { background: #d4d4d8; border-radius: 9999px; }
    .ds-preview { background-image: repeating-linear-gradient(45deg,transparent,transparent 10px,rgba(0,0,0,.02) 10px,rgba(0,0,0,.02) 11px); }
    .dark .ds-preview { background-image: repeating-linear-gradient(45deg,transparent,transparent 10px,rgba(255,255,255,.02) 10px,rgba(255,255,255,.02) 11px); }
    pre code { white-space: pre-wrap; word-break: break-word; }
  </style>
</head>
<body class="bg-zinc-50 dark:bg-zinc-950 text-zinc-900 dark:text-zinc-100 font-sans antialiased"
      x-init="$watch('dark', v => localStorage.setItem('ds-theme', v ? 'dark' : 'light'))">

  <!-- TOP NAV -->
  <header class="fixed top-0 inset-x-0 h-14 z-50 bg-white/90 dark:bg-zinc-900/90 backdrop-blur-md border-b border-zinc-200 dark:border-zinc-800 flex items-center px-6 gap-4 justify-between">
    <div class="flex items-center gap-3">
      <div class="w-8 h-8 rounded-xl bg-primary flex items-center justify-center text-dark font-black text-sm">{LOGO_LETTER}</div>
      <div>
        <span class="font-bold text-sm">{PROJECT_NAME}</span>
        <span class="text-xs text-zinc-400 ml-2">Design System</span>
      </div>
    </div>
    <div class="flex items-center gap-3">
      <!-- Search -->
      <div x-data="{ q: '' }" class="relative">
        <svg class="absolute left-3 top-1/2 -translate-y-1/2 size-3.5 text-zinc-400" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/></svg>
        <input x-model="q" @input="$dispatch('ds-search', {q})"
               placeholder="Buscar..." type="search"
               class="w-52 pl-8 pr-3 py-1.5 text-xs rounded-full border border-zinc-200 dark:border-zinc-700 bg-zinc-100 dark:bg-zinc-800 focus:outline-none focus:ring-2 focus:ring-primary/30">
      </div>
      <span class="text-[10px] font-bold uppercase tracking-widest px-2 py-1 rounded-full bg-zinc-100 dark:bg-zinc-800 text-zinc-400">v{VERSION}</span>
      <!-- Dark toggle -->
      <button @click="dark = !dark" class="w-8 h-8 rounded-full border border-zinc-200 dark:border-zinc-700 flex items-center justify-center text-zinc-500 hover:text-zinc-900 dark:hover:text-zinc-100 transition-colors">
        <svg x-show="!dark" class="size-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z"/></svg>
        <svg x-show="dark" x-cloak class="size-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"/></svg>
      </button>
    </div>
  </header>

  <div class="flex pt-14 min-h-screen">

    <!-- SIDEBAR -->
    <aside class="fixed left-0 top-14 w-56 h-[calc(100vh-3.5rem)] overflow-y-auto ds-nav bg-white dark:bg-zinc-900 border-r border-zinc-200 dark:border-zinc-800 py-5 px-3">
      <nav class="space-y-0.5 text-sm">
        <p class="text-[10px] font-bold uppercase tracking-widest text-zinc-400 px-3 py-2">Tokens</p>
        <a href="#section-colors" class="flex items-center gap-2 px-3 py-1.5 rounded-xl text-zinc-500 dark:text-zinc-400 hover:bg-zinc-100 dark:hover:bg-zinc-800 hover:text-zinc-900 dark:hover:text-zinc-100 transition">
          <span class="w-2 h-2 rounded-full" style="background:{PRIMARY_HEX}"></span>Cores
        </a>
        <a href="#section-typography" class="flex items-center gap-2 px-3 py-1.5 rounded-xl text-zinc-500 dark:text-zinc-400 hover:bg-zinc-100 dark:hover:bg-zinc-800 transition">
          <span class="w-2 h-2 rounded-full bg-blue-400"></span>Tipografia
        </a>

        <p class="text-[10px] font-bold uppercase tracking-widest text-zinc-400 px-3 py-2 pt-4">Componentes</p>
        <!-- GERAR UM LINK POR CATEGORIA/COMPONENTE: -->
        <!-- <a href="#comp-{slug}" class="...">nome</a> -->
        {NAV_COMPONENT_LINKS}

        <p class="text-[10px] font-bold uppercase tracking-widest text-zinc-400 px-3 py-2 pt-4">Livewire</p>
        {NAV_LIVEWIRE_LINKS}
      </nav>
    </aside>

    <!-- MAIN -->
    <main class="ml-56 flex-1 px-10 py-10 max-w-5xl"
          x-data="{ search: '' }" @ds-search.window="search = $event.detail.q.toLowerCase()">

      <!-- HERO -->
      <div class="mb-14 pb-10 border-b border-zinc-200 dark:border-zinc-800">
        <h1 class="text-4xl font-black tracking-tight mb-1">{PROJECT_NAME}</h1>
        <p class="text-zinc-400 text-sm">Design System · Inventário completo de componentes e tokens</p>
        <div class="flex gap-8 mt-8">
          <div><div class="text-3xl font-black" style="color:{PRIMARY_HEX}">{BLADE_COUNT}</div><div class="text-xs text-zinc-400 uppercase tracking-wider mt-1">Blade</div></div>
          <div><div class="text-3xl font-black text-blue-500">{LIVEWIRE_COUNT}</div><div class="text-xs text-zinc-400 uppercase tracking-wider mt-1">Livewire</div></div>
          <div><div class="text-3xl font-black text-purple-400">{TOKEN_COUNT}</div><div class="text-xs text-zinc-400 uppercase tracking-wider mt-1">Tokens</div></div>
          <div class="ml-auto flex items-center gap-2 text-xs text-zinc-400 bg-zinc-100 dark:bg-zinc-800 px-4 py-2 rounded-2xl self-start">
            <span class="w-2 h-2 rounded-full bg-green-400 animate-pulse"></span>
            Laravel {LARAVEL_V} · Livewire {LIVEWIRE_V} · Tailwind v4
          </div>
        </div>
      </div>

      <!-- ===== TOKENS: CORES ===== -->
      <section id="section-colors" class="mb-14" x-show="!search || 'cores tokens paleta colors'.includes(search)">
        <h2 class="text-xl font-bold mb-6">🎨 Tokens de Cores</h2>
        <div class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-3">
          <!-- REPETIR PARA CADA TOKEN DE COR: -->
          <!-- TOKEN_COLOR_SWATCH -->
          <!--
          <div class="rounded-2xl overflow-hidden border border-zinc-200 dark:border-zinc-700 cursor-pointer hover:scale-105 transition-transform group"
               title="Clique para copiar" @click="navigator.clipboard.writeText('{HEX}'); $el.querySelector('.copy-msg').classList.remove('opacity-0')">
            <div class="h-20 relative" style="background:{HEX}">
              <div class="copy-msg opacity-0 transition absolute inset-0 bg-black/20 flex items-center justify-center text-white text-xs font-bold">Copiado!</div>
            </div>
            <div class="p-3 bg-white dark:bg-zinc-900">
              <div class="text-xs font-bold">{TOKEN_NAME}</div>
              <div class="text-[10px] font-mono text-zinc-400">{HEX}</div>
              <div class="text-[10px] text-zinc-400">{CSS_VAR}</div>
            </div>
          </div>
          -->
          {COLOR_SWATCHES}
        </div>
      </section>

      <!-- ===== TOKENS: TIPOGRAFIA ===== -->
      <section id="section-typography" class="mb-14" x-show="!search || 'tipografia fonte typography font'.includes(search)">
        <h2 class="text-xl font-bold mb-6">🔤 Tipografia</h2>
        <div class="bg-white dark:bg-zinc-900 rounded-3xl border border-zinc-200 dark:border-zinc-800 divide-y divide-zinc-100 dark:divide-zinc-800 overflow-hidden">
          <div class="flex items-baseline gap-6 px-6 py-4"><span class="font-mono text-[10px] text-zinc-400 w-20 shrink-0">text-4xl/black</span><span class="text-4xl font-black">Título principal</span></div>
          <div class="flex items-baseline gap-6 px-6 py-4"><span class="font-mono text-[10px] text-zinc-400 w-20 shrink-0">text-2xl/bold</span><span class="text-2xl font-bold">Heading secundário</span></div>
          <div class="flex items-baseline gap-6 px-6 py-4"><span class="font-mono text-[10px] text-zinc-400 w-20 shrink-0">text-lg/semibold</span><span class="text-lg font-semibold">Subtítulo de seção</span></div>
          <div class="flex items-baseline gap-6 px-6 py-4"><span class="font-mono text-[10px] text-zinc-400 w-20 shrink-0">text-sm/normal</span><span class="text-sm text-zinc-600 dark:text-zinc-400">Corpo do texto · fonte: {FONT_NAME}</span></div>
          <div class="flex items-baseline gap-6 px-6 py-4"><span class="font-mono text-[10px] text-zinc-400 w-20 shrink-0">text-xs/bold/caps</span><span class="text-xs font-bold uppercase tracking-widest text-zinc-400">CAPTION / LABEL</span></div>
        </div>
      </section>

      <!-- ===== COMPONENTES ===== -->
      <!-- Para CADA COMPONENTE gerar esta seção: -->
      <!--
      <section id="comp-{SLUG}" class="mb-10"
               x-show="!search || '{NAME} {CATEGORY} {TAG}'.includes(search)">
        <div class="flex items-start justify-between mb-3">
          <div>
            <div class="flex items-center gap-2 mb-0.5">
              <h3 class="text-sm font-bold"><code class="font-mono px-1.5 py-0.5 bg-zinc-100 dark:bg-zinc-800 rounded text-primary">&lt;x-{TAG}&gt;</code></h3>
              <span class="text-[10px] font-bold uppercase tracking-widest px-2 py-0.5 rounded-full bg-zinc-100 dark:bg-zinc-800 text-zinc-400">{CATEGORY}</span>
            </div>
            <p class="text-xs text-zinc-400">{DESCRIPTION}</p>
          </div>
          <span class="font-mono text-[10px] text-zinc-400">components/{PATH}</span>
        </div>

        <!-- Preview ao vivo -->
        <div class="ds-preview rounded-3xl border border-zinc-200 dark:border-zinc-800 p-8 mb-2 flex flex-wrap items-center justify-center gap-4 min-h-24 bg-white dark:bg-zinc-900/40">
          {LIVE_PREVIEW_HTML}
        </div>

        <!-- Tabs: Props | Código | Variantes -->
        <div x-data="{tab:'code'}" class="rounded-2xl border border-zinc-200 dark:border-zinc-800 overflow-hidden text-sm">
          <div class="flex border-b border-zinc-200 dark:border-zinc-800 bg-zinc-50 dark:bg-zinc-900/60">
            <button @click="tab='props'" :class="tab==='props'?'border-b-2 text-primary':'text-zinc-400'" class="border-primary px-4 py-2 text-xs font-semibold uppercase tracking-wider transition">Props</button>
            <button @click="tab='code'"  :class="tab==='code'?'border-b-2 text-primary':'text-zinc-400'"  class="border-primary px-4 py-2 text-xs font-semibold uppercase tracking-wider transition">Código</button>
            {HAS_VARIANTS_TAB}
          </div>
          <div x-show="tab==='props'" class="p-5 overflow-x-auto">
            <table class="w-full text-xs">
              <thead><tr class="text-left text-zinc-400">
                <th class="pb-2 pr-4 font-semibold uppercase text-[10px] tracking-wider">Prop</th>
                <th class="pb-2 pr-4 font-semibold uppercase text-[10px] tracking-wider">Tipo</th>
                <th class="pb-2 pr-4 font-semibold uppercase text-[10px] tracking-wider">Padrão</th>
                <th class="pb-2 font-semibold uppercase text-[10px] tracking-wider">Valores</th>
              </tr></thead>
              <tbody class="divide-y divide-zinc-100 dark:divide-zinc-800">
                {PROPS_ROWS}
              </tbody>
            </table>
          </div>
          <div x-show="tab==='code'" class="relative">
            <button @click="navigator.clipboard.writeText(`{ESCAPED_CODE_EXAMPLES}`)"
                    class="absolute top-3 right-3 z-10 text-[10px] font-bold uppercase tracking-wider px-2 py-1 rounded bg-zinc-700 text-zinc-300 hover:bg-zinc-600 transition">Copiar</button>
            <pre class="bg-zinc-900 text-zinc-300 p-5 text-xs leading-relaxed overflow-x-auto"><code>{BLADE_CODE_EXAMPLES}</code></pre>
          </div>
          <div x-show="tab==='variants'" x-cloak class="p-6 flex flex-wrap gap-3">
            {VARIANTS_HTML}
          </div>
        </div>
      </section>
      -->
      {COMPONENT_SECTIONS}

      <!-- ===== LIVEWIRE ===== -->
      <div class="mt-20 mb-8 pt-10 border-t border-zinc-200 dark:border-zinc-800">
        <h2 class="text-xl font-bold mb-1">⚡ Componentes Livewire</h2>
        <p class="text-xs text-zinc-400 mb-8">Componentes interativos com estado no servidor (VOLT)</p>
      </div>
      <!--
      Para cada Livewire gerar:
      <section id="lw-{SLUG}" class="mb-8 rounded-3xl border border-blue-200 dark:border-blue-900 overflow-hidden"
               x-show="!search || '{NAME} livewire'.includes(search)">
        <div class="bg-blue-50 dark:bg-blue-950/50 px-6 py-4 flex items-center justify-between">
          <div>
            <code class="font-mono text-sm font-bold text-blue-700 dark:text-blue-300">&lt;livewire:{TAG} /&gt;</code>
            <p class="text-xs text-blue-500 mt-0.5">{DESCRIPTION}</p>
          </div>
          <span class="text-[10px] font-bold uppercase tracking-widest px-2 py-1 rounded-full bg-blue-100 dark:bg-blue-900 text-blue-500">VOLT</span>
        </div>
        <div class="p-6 grid grid-cols-2 gap-6 bg-white dark:bg-zinc-900 text-xs">
          <div>
            <h4 class="font-bold uppercase tracking-widest text-zinc-400 text-[10px] mb-3">Propriedades</h4>
            <table class="w-full"><thead><tr class="text-zinc-400"><th class="pb-1 text-left">Nome</th><th class="pb-1 text-left">Tipo</th><th class="pb-1 text-left">Padrão</th></tr></thead>
            <tbody class="divide-y divide-zinc-100 dark:divide-zinc-800">{LW_PROPS_ROWS}</tbody></table>
          </div>
          <div>
            <h4 class="font-bold uppercase tracking-widest text-zinc-400 text-[10px] mb-3">Actions</h4>
            <table class="w-full"><thead><tr class="text-zinc-400"><th class="pb-1 text-left">Action</th><th class="pb-1 text-left">Descrição</th></tr></thead>
            <tbody class="divide-y divide-zinc-100 dark:divide-zinc-800">{LW_ACTIONS_ROWS}</tbody></table>
          </div>
        </div>
      </section>
      -->
      {LIVEWIRE_SECTIONS}

      <!-- FOOTER -->
      <footer class="mt-24 pt-8 border-t border-zinc-200 dark:border-zinc-800 text-center text-xs text-zinc-400 pb-10">
        Gerado por <strong>Laravel Design System Skill</strong> · {PROJECT_NAME} · {DATE}
      </footer>

    </main>
  </div>
</body>
</html>
```

### 11.3 Live preview — renderização de componentes no browser

Para cada componente, gerar HTML equivalente com classes Tailwind (sem PHP):

| Componente | Live Preview HTML |
|---|---|
| `<x-button variant="primary">` | `<button style="background:#B2F142" class="inline-flex items-center gap-2 font-semibold px-6 py-2.5 rounded-full text-sm transition hover:brightness-95 shadow-lg">Ação</button>` |
| `<x-badge color="brand">` | `<span style="background:rgba(178,241,66,0.1);color:#86b51f" class="inline-flex items-center font-bold uppercase tracking-wider rounded-lg ring-1 px-2.5 py-1 text-xs">Badge</span>` |
| `<x-card>` | `<div class="bg-white dark:bg-zinc-900 border border-zinc-200 dark:border-zinc-800 rounded-3xl shadow-sm p-6 w-48">Conteúdo do card</div>` |
| `<x-stat-card label="..." value="...">` | Grid com valor grande + label pequeno + trend badge |
| `<x-modal>` | Preview estático mostrando modal aberto (sem JS) |
| `<x-form.input>` | Input renderizado com todas as classes |
| `<x-badge color="*">` | Todos os swatches de cores inline |
| `<x-button variant="*">` | Todos os botões (primary/secondary/danger/ghost) inline |

### 11.4 Regras de geração do catálogo

1. **Tokens de cor**: extrair do `@theme {}` e gerar swatches clicáveis (click = copy HEX)
2. **Variantes inline**: componentes com `match($variant)` mostram todas as variantes na preview
3. **Código Blade**: mostrar 3-5 exemplos comuns por componente
4. **Livewire**: tabela de props + actions; nota "estado no servidor"
5. **Busca Alpine**: `x-show="!search || '{tags}'.includes(search)"` em cada seção
6. **IDs âncora**: `id="comp-{slug}"` e `id="lw-{slug}"` em todas as seções
7. **Ordem**: tokens → layout → actions → forms → feedback → data → overlays → navigation → livewire

---

## SEÇÃO 12 — Guia de Uso (usage-guide.md)

```markdown
# Guia de Uso — Design System TALL Stack

## Instalação em novo projeto

```bash
# Copiar componentes
cp -r docs/design-system/components/* resources/views/components/

# Adicionar tokens ao CSS
cat docs/design-system/design-tokens.css >> resources/css/app.css

# Build
npm run build && php artisan view:clear
```

## Convenções de nomenclatura

- Componentes Blade: `kebab-case` — `<x-stat-card>`, `<x-tall-ui.badge>`
- Subcomponentes: `<x-tall-ui.table.header>`, `<x-tall-ui.modal.confirm>`
- Livewire VOLT: prefixo `⚡` no arquivo — `⚡index.blade.php`
- Props booleanas: sem valor = true — `<x-button disabled />`

## Os 5 padrões mais comuns

### 1. Modal com formulário Livewire
```blade
<x-tall-ui.modal name="create-form" wire:model="showCreateModal">
    <form wire:submit="save">
        <x-tall-ui.form.input wire:model="name" placeholder="Nome" />
        <x-button type="submit">Salvar</x-button>
    </form>
</x-tall-ui.modal>
```

### 2. Toast notification
```blade
{{-- Livewire action: --}}
$this->dispatch('notify', type: 'success', message: 'Salvo com sucesso!');

{{-- No layout (uma vez apenas): --}}
<x-tall-ui.toast />
```

### 3. Tabela com badges de status
```blade
<x-tall-ui.table>
    <x-slot name="headers">
        <x-tall-ui.table.header>Nome</x-tall-ui.table.header>
        <x-tall-ui.table.header>Status</x-tall-ui.table.header>
    </x-slot>
    @foreach($items as $item)
        <x-tall-ui.table.row>
            <x-tall-ui.table.cell>{{ $item->name }}</x-tall-ui.table.cell>
            <x-tall-ui.table.cell>
                <x-badge color="{{ $item->isActive() ? 'green' : 'red' }}">
                    {{ $item->status }}
                </x-badge>
            </x-tall-ui.table.cell>
        </x-tall-ui.table.row>
    @endforeach
</x-tall-ui.table>
```

### 4. Stat cards de dashboard
```blade
<div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
    <x-tall-ui.stat-card label="Total" value="R$ 42.000" trend="up" trendValue="12%" />
    <x-tall-ui.stat-card label="Pendente" value="R$ 8.500" trend="down" trendValue="3%" />
    <x-tall-ui.stat-card label="Contratos" value="27" />
</div>
```

### 5. Empty state
```blade
<x-tall-ui.empty-state
    title="Nenhum resultado"
    description="Tente ajustar os filtros de busca."
    icon="magnifying-glass">
    <x-button variant="secondary">Limpar filtros</x-button>
</x-tall-ui.empty-state>
```

## Autorização com Gates
```php
// AppServiceProvider.php
Gate::define('manage-contracts', fn(User $u) => in_array($u->role, ['ADMIN', 'RECEIVABLES']));
```

```blade
@can('manage-contracts')
    <x-button variant="danger" wire:click="delete">Excluir</x-button>
@endcan
```
```

---

## SEÇÃO 13 — Checklist de Qualidade

Antes de entregar os artefatos, verificar:

- [ ] `inventory.md` tem TODOS os componentes com props documentadas
- [ ] `catalog.html` abre no browser sem servidor (testar mentalmente)
- [ ] Dark mode toggle no catálogo (persiste em localStorage)
- [ ] Busca filtra componentes em tempo real via Alpine
- [ ] Todos os swatches têm HEX + CSS var + uso
- [ ] Todos os componentes têm pelo menos 1 live preview + 2 exemplos Blade
- [ ] Variantes de button e badge são todas visíveis na preview
- [ ] `design-system.json` tem tokens, caminhos de arquivos e metadados
- [ ] Footer do catálogo: nome do projeto + data de geração
- [ ] Navegação lateral tem link para cada componente catalogado
