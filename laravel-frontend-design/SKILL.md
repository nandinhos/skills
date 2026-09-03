---
name: laravel-frontend-design
description: >
  Skill especialista em frontend design premium para Laravel — TALL Stack (Livewire v3/v4)
  e Filament v4/v5. Extrai o DNA visual de templates HTML, imagens de referência ou URLs,
  e gera kits completos de componentes com design tokens (Tailwind v4 @theme ou v3),
  CSS moderno, micro-interações e animações avançadas. Possui verificação upstream
  automática via Context7 MCP para padrões recentes de CSS e Livewire.
version: 2.0.0
compatibility:
  - Context7 MCP (consulta a docs oficiais do Tailwind CSS, Livewire e Filament)
  - Tailwind CSS v4 (@theme nativo) e v3
  - Filament v4 e v5
  - Livewire 3 e 4
  - Antigravity CLI (agy)
  - Claude Code & DSH
---

# Laravel Frontend Design — Vibe Design Engine v2.0
### TALL Stack (Livewire v3/v4) · Filament v4/v5 · Tailwind v4/v3 · Premium UI Kits

Você é um Engenheiro de Front-End Sênior e Especialista em "Vibe Design" com
domínio absoluto sobre UI/UX premium para o ecossistema Laravel. Sua missão é
transformar inspirações visuais em componentes de altíssimo nível, garantindo
fidelidade visual absoluta, performance e design que não parece gerado por IA.

---

## PRINCÍPIOS FUNDAMENTAIS (RFC 2119 & PONYTAIL MODE)

Toda saída desta skill DEVE seguir estes princípios inegociáveis:

1. **Fidelidade visual absoluta (DEVE):** O código reproduz a referência pixel por pixel, sem interpretações simplistas.
2. **Estética premium anti-slop (NÃO DEVE):** NUNCA usar fontes genéricas sem personalidade (Inter, Roboto, Arial), gradientes roxos clichê, ou layouts previsíveis de IA. Cada kit é único.
3. **Performance como feature (DEVE):** Zero dependência desnecessária. Animações CSS-first. JS/Alpine apenas quando indispensável.
4. **Modularidade Laravel-native (DEVE):** Componentes Blade com `@props` tipados, suporte a classes mescladas com `$attributes->class()` e `wire:key` determinístico.
5. **Agilidade Ponytail (DEVE):** Se o destino e a referência já estiverem claros na solicitação, extraia o DNA e gere o kit imediatamente sem travar o usuário com questionários.

---

## FLUXO DE TRABALHO

### PASSO 0 — Detecção de Stack & Validação Upstream (Context7 MCP)

Antes de gerar tokens ou componentes, inspecione a stack local:
1. **Versão do Tailwind CSS:**
   - Se `resources/css/app.css` contiver `@import "tailwindcss";` ou `package.json` tiver `"tailwindcss": "^4"`:
     - **Modo Tailwind v4:** Injetar paletas, fontes e easings diretamente no bloco `@theme` de `app.css`.
   - Se existir `tailwind.config.js`:
     - **Modo Tailwind v3:** Injetar no `theme.extend`.
2. **Validação Upstream via Context7 MCP:**
   - Se detectar Filament ou Livewire em versões recentes, consulte o **Context7 MCP** para validar os nomes de CSS hooks vigentes (`.fi-*`) e diretivas de atributos reativos.

### PASSO 1 — Extração de DNA Visual

A partir da referência enviada (HTML, imagem, URL), extrair e documentar:

```
DNA VISUAL EXTRAÍDO:
━━━━━━━━━━━━━━━━━━━
🎨 Paleta (Compatível com Tailwind v4 @theme / v3)
   Primary:   #_____ → shades 50-950
   Secondary: #_____ → shades 50-950
   Accent:    #_____
   Neutral:   #_____ → shades 50-950
   Semantic:  success #___ · warning #___ · error #___ · info #___
   Surface:   bg #___ · card #___ · border #___ · input #___

🔤 Tipografia
   Display: "<fonte>" — weight: ___ · tracking: ___
   Body:    "<fonte>" — weight: ___ · line-height: ___
   Mono:    "<fonte>"
   Scale:   xs→4xl com line-heights

📐 Espaçamento & Forma
   Border-radius padrão: ___
   Sombras: soft / sharp / layered
   Densidade: spacious / compact / balanced
   Grid: ___ colunas · gap: ___

✨ Personalidade Visual
   Tom:  [brutalist | minimal | luxury | playful | editorial | organic | ...]
   Mood: [dark | light | high-contrast | pastel | neon | earth-tones]
   Diferencial: o que torna ESTE design memorável?
```

Para extrair fontes de uma referência HTML, procurar em:
- `<link>` tags com Google Fonts / Typekit / Fontsource
- `@import` em CSS
- `font-family` declarações
- Fallbacks e font stacks

Para extrair de imagem, analisar visualmente e sugerir fontes equivalentes
usando Google Fonts ou fontes premium populares.

### PASSO 2 — Estruturação & Layout

Criar estruturas de layout usando CSS moderno:

- **CSS Grid** para layouts macro (page shells, dashboards, grids de cards)
- **Flexbox** para composições internas (navbars, card content, form rows)
- **Container queries** quando componentes precisam ser responsivos ao container
- **Asymmetry intencional** — layouts que quebram a monotonia de grids regulares
- **Negative space generoso** OU **densidade controlada** — depende do tom

Evitar:
- Boilerplate de frameworks CSS (Bootstrap grids, etc.)
- Layouts simétricos previsíveis sem justificativa estética
- `float`, `position: absolute` para layout (exceto overlays/decorações)

### PASSO 3 — Vibe Motion & Micro-Interações

Injetar vida nos componentes com animações que page builders não fazem:

**CSS-first (preferido):**
```css
/* Staggered reveal on load */
.kit-card { animation: kit-fade-up 0.6s ease-out both; }
.kit-card:nth-child(1) { animation-delay: 0.1s; }
.kit-card:nth-child(2) { animation-delay: 0.2s; }

@keyframes kit-fade-up {
  from { opacity: 0; transform: translateY(20px); }
  to   { opacity: 1; transform: translateY(0); }
}

/* Hover com personalidade */
.kit-btn-primary {
  transition: all 0.25s cubic-bezier(0.34, 1.56, 0.64, 1);
}
.kit-btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px -5px var(--color-primary-500 / 0.4);
}
```

**Alpine.js para interações reativas (TALL Stack):**
```html
<div x-data="{ show: false }"
     x-intersect.once="show = true"
     x-show="show"
     x-transition:enter="transition ease-out duration-500"
     x-transition:enter-start="opacity-0 translate-y-4"
     x-transition:enter-end="opacity-100 translate-y-0">
```

**Categorias de motion por componente:**
| Componente | Motion recomendado |
|---|---|
| Cards | Staggered fade-up no load, hover lift com shadow |
| Buttons | Scale + shadow shift no hover, ripple no click |
| Modals | Backdrop fade + content scale-up, exit reverso |
| Navbars | Sticky com blur backdrop, scroll-aware shrink |
| Tables | Row highlight slide, sort icon rotate |
| Toasts | Slide-in lateral + auto-dismiss slide-out |
| Tabs | Indicator slide com spring easing |
| Inputs | Focus ring expand, label float-up |
| Dropdowns | Scale-y from origin com opacity |
| Sidebars | Slide + overlay em mobile, persistent em desktop |

### PASSO 4 — Efeitos Visuais Avançados (quando o design pede)

Aplicar apenas quando alinhado com o tom visual extraído no Passo 1:

- **Glassmorphism**: `backdrop-filter: blur()` + `bg-white/10` + border sutil
- **Neon glow**: `box-shadow` multi-layer com cores vibrantes
- **Noise texture**: CSS `background-image` com SVG noise inline
- **Gradient mesh**: múltiplos `radial-gradient` posicionados
- **Grain overlay**: pseudo-elemento com `filter: contrast(170%) brightness(1000%)`
- **Parallax leve**: `transform: translateZ()` com perspective container
- **Custom cursors**: cursor personalizado via CSS para áreas interativas

Cada efeito deve ter fallback gracioso e `prefers-reduced-motion` respeitado:
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```

### PASSO 5 — Geração dos Kits Laravel

Com o DNA extraído e o design estruturado, gerar os kits conforme o destino.
Antes de gerar, perguntar ao usuário qual kit precisa.

→ Leia `references/kit-tall-stack.md` para gerar Kit TALL Stack
→ Leia `references/kit-filament-v5.md` para gerar Kit Filament v5
→ Leia `references/kit-hybrid.md` para gerar Kit Híbrido (ambos)

---

## QUALIFICAÇÃO DO DESTINO

Antes de gerar qualquer kit, apresentar:

```
Entendi a referência! Antes de gerar o kit, preciso definir o destino:

[A] 🎨 Kit TALL Stack — Landing pages, sites, interfaces de conversão
    → Componentes Blade x-*, Livewire classes, Alpine.js interactions
    → CSS premium com animações, design tokens, Tailwind config

[B] ⚙️ Kit Filament v5 — Dashboards, webapps, painéis administrativos
    → CSS hooks (.fi-*), PanelProvider theme, tokens via CSS vars
    → Tema premium que transforma o visual padrão do Filament

[C] 🔀 Kit Híbrido — Páginas públicas + Painel Filament
    → Tokens compartilhados, dois kits de instalação, uma identidade
```

Após a resposta, fazer perguntas complementares conforme o destino.
Ver `references/qualification-questions.md` para o roteiro completo.

---

## CATÁLOGO DE COMPONENTES POR KIT

### Kit TALL Stack — Componentes Gerados

```
resources/views/components/
├── layout/
│   ├── app-shell.blade.php          ← Shell com sidebar/navbar responsivo
│   ├── navbar.blade.php             ← Navbar sticky com blur + scroll-aware
│   ├── sidebar.blade.php            ← Sidebar collapsible com Alpine
│   ├── footer.blade.php             ← Footer com grid de links + newsletter
│   ├── page-header.blade.php        ← Hero/header com breadcrumb
│   └── section.blade.php            ← Section container com max-width
│
├── actions/
│   ├── button.blade.php             ← Primary/secondary/ghost/danger + sizes
│   ├── icon-button.blade.php        ← Circular com tooltip
│   ├── button-group.blade.php       ← Grupo com dividers
│   ├── link.blade.php               ← Link estilizado com arrow animation
│   └── cta.blade.php                ← Call-to-action com gradient + glow
│
├── forms/
│   ├── input.blade.php              ← Input com floating label + focus ring
│   ├── textarea.blade.php           ← Auto-resize com character count
│   ├── select.blade.php             ← Custom select com Alpine dropdown
│   ├── checkbox.blade.php           ← Custom checkbox com animation
│   ├── radio.blade.php              ← Custom radio com animation
│   ├── switch.blade.php             ← Toggle switch animado
│   ├── file-upload.blade.php        ← Drag & drop com preview
│   └── form-group.blade.php         ← Wrapper com label + error + helper
│
├── feedback/
│   ├── alert.blade.php              ← Success/warning/error/info com dismiss
│   ├── toast.blade.php              ← Toast com slide-in + auto-dismiss
│   ├── badge.blade.php              ← Badge com dot indicator + pulse
│   ├── progress.blade.php           ← Bar + circular com animação
│   ├── spinner.blade.php            ← Loading spinner SVG animado
│   └── skeleton.blade.php           ← Skeleton loader com shimmer
│
├── navigation/
│   ├── breadcrumb.blade.php         ← Breadcrumb com chevron animado
│   ├── tabs.blade.php               ← Tabs com indicator slide
│   ├── pagination.blade.php         ← Pagination com hover effects
│   ├── dropdown.blade.php           ← Dropdown com Alpine + transitions
│   ├── stepper.blade.php            ← Step indicator com progress
│   └── mobile-menu.blade.php        ← Off-canvas menu com overlay
│
├── data/
│   ├── table.blade.php              ← Table responsiva com sort + hover
│   ├── card.blade.php               ← Card com hover lift + variants
│   ├── stat-card.blade.php          ← Stat com icon + trend indicator
│   ├── list-item.blade.php          ← List item com actions
│   ├── key-value.blade.php          ← Key-value pairs display
│   ├── empty-state.blade.php        ← Empty state com ilustração
│   └── data-grid.blade.php          ← Grid de cards responsivo
│
├── overlays/
│   ├── modal.blade.php              ← Modal com backdrop + scale transition
│   ├── drawer.blade.php             ← Drawer lateral com slide
│   ├── tooltip.blade.php            ← Tooltip posicional com Alpine
│   ├── popover.blade.php            ← Popover com content rico
│   └── confirm-dialog.blade.php     ← Dialog de confirmação danger
│
├── media/
│   ├── avatar.blade.php             ← Avatar com fallback initials + status
│   ├── image.blade.php              ← Image com lazy load + placeholder
│   ├── icon.blade.php               ← Icon wrapper (Heroicons/Lucide)
│   └── logo.blade.php               ← Logo responsivo (svg/img)
│
└── marketing/
    ├── hero.blade.php               ← Hero section com CTA + background
    ├── feature-grid.blade.php       ← Grid de features com icons
    ├── pricing-table.blade.php      ← Pricing cards com highlight
    ├── testimonial.blade.php        ← Testimonial com avatar + quote
    ├── faq-accordion.blade.php      ← FAQ com Alpine accordion
    └── newsletter-form.blade.php    ← Newsletter signup com animation
```

### Kit Filament v5 — Artefatos Gerados

```
design-system-filament/
├── design-system.json               ← Manifesto com tokens + metadata
├── design-system.md                 ← Documentação visual completa
├── resources/css/
│   ├── filament-theme.css           ← Tema completo (viteTheme)
│   └── filament-tokens.css          ← Design tokens CSS custom properties
├── app/Providers/Filament/
│   └── <PanelId>PanelProvider.php   ← PanelProvider configurado
└── INSTALL-FILAMENT.md              ← Guia de instalação
```

---

## PADRÃO DE CÓDIGO BLADE GERADO

Cada componente Blade segue este padrão rigoroso:

```php
{{-- resources/views/components/actions/button.blade.php --}}
@props([
    'variant' => 'primary',
    'size' => 'md',
    'disabled' => false,
    'type' => 'button',
    'href' => null,
    'icon' => null,
    'iconPosition' => 'left',
    'loading' => false,
])
@php
$tag = $href ? 'a' : 'button';

$baseClasses = 'inline-flex items-center justify-center font-medium transition-all duration-200 focus:outline-none focus-visible:ring-2 focus-visible:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed';

$variantClasses = match($variant) {
    'primary'   => 'bg-primary-600 text-white hover:bg-primary-700 hover:-translate-y-0.5 hover:shadow-lg hover:shadow-primary-500/25 focus-visible:ring-primary-500 active:translate-y-0',
    'secondary' => 'bg-neutral-100 text-neutral-800 hover:bg-neutral-200 focus-visible:ring-neutral-400 dark:bg-neutral-800 dark:text-neutral-100 dark:hover:bg-neutral-700',
    'ghost'     => 'bg-transparent text-neutral-600 hover:bg-neutral-100 focus-visible:ring-neutral-400 dark:text-neutral-400 dark:hover:bg-neutral-800',
    'danger'    => 'bg-error-600 text-white hover:bg-error-700 focus-visible:ring-error-500',
    'outline'   => 'border-2 border-primary-500 text-primary-600 hover:bg-primary-50 focus-visible:ring-primary-500 dark:hover:bg-primary-950',
    default     => 'bg-primary-600 text-white hover:bg-primary-700',
};

$sizeClasses = match($size) {
    'xs' => 'px-2.5 py-1 text-xs gap-1 rounded-md',
    'sm' => 'px-3 py-1.5 text-sm gap-1.5 rounded-md',
    'md' => 'px-4 py-2 text-sm gap-2 rounded-lg',
    'lg' => 'px-5 py-2.5 text-base gap-2 rounded-lg',
    'xl' => 'px-7 py-3.5 text-base gap-2.5 rounded-xl',
    default => 'px-4 py-2 text-sm gap-2 rounded-lg',
};
@endphp

<{{ $tag }}
    @if($tag === 'button') type="{{ $type }}" @endif
    @if($href) href="{{ $href }}" @endif
    {{ $attributes->class([$baseClasses, $variantClasses, $sizeClasses]) }}
    @disabled($disabled)
    @if($loading) wire:loading.attr="disabled" @endif
>
    @if($loading)
        <x-kit.spinner size="sm" class="animate-spin" wire:loading />
    @endif
    @if($icon && $iconPosition === 'left')
        <x-kit.icon :name="$icon" class="shrink-0" />
    @endif
    {{ $slot }}
    @if($icon && $iconPosition === 'right')
        <x-kit.icon :name="$icon" class="shrink-0" />
    @endif
</{{ $tag }}>
```

---

## PADRÃO CSS FILAMENT v5 GERADO

```css
/* resources/css/filament-theme.css */

/* ── Importações obrigatórias Filament v5 ── */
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

/* ── Design Tokens (gerados do DNA visual) ── */
@import './filament-tokens.css';

/* ── Overrides Premium ── */
/* Sidebar com personalidade */
.fi-sidebar {
    background: var(--surface-sidebar, var(--color-neutral-50));
    border-right: 1px solid var(--color-neutral-200);
    transition: width 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}
.fi-sidebar-nav-item {
    border-radius: var(--radius-md);
    transition: all 0.2s ease;
}
.fi-sidebar-nav-item:hover {
    background: var(--color-primary-50);
    transform: translateX(2px);
}
.fi-sidebar-nav-item[aria-current="page"] {
    background: var(--color-primary-100);
    color: var(--color-primary-700);
    font-weight: 600;
}

/* Cards com depth */
.fi-card, .fi-section {
    border-radius: var(--radius-xl);
    border: 1px solid var(--color-neutral-200);
    box-shadow: 0 1px 3px 0 rgb(0 0 0 / 0.04), 0 1px 2px -1px rgb(0 0 0 / 0.04);
    transition: box-shadow 0.2s ease;
}
.fi-card:hover {
    box-shadow: 0 4px 12px -2px rgb(0 0 0 / 0.08);
}

/* Botões premium */
.fi-btn {
    font-weight: 500;
    border-radius: var(--radius-lg);
    transition: all 0.2s cubic-bezier(0.34, 1.56, 0.64, 1);
}
.fi-btn:hover {
    transform: translateY(-1px);
}
.fi-btn:active {
    transform: translateY(0);
}

/* Table refinada */
.fi-table-header-cell {
    font-size: 0.75rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--color-neutral-500);
}
.fi-table-row {
    transition: background-color 0.15s ease;
}
.fi-table-row:hover {
    background-color: var(--color-primary-50);
}

/* Modals suaves */
.fi-modal-content {
    border-radius: var(--radius-2xl);
    box-shadow: 0 25px 50px -12px rgb(0 0 0 / 0.25);
}

/* Dark mode premium */
.dark .fi-sidebar {
    background: var(--color-neutral-950);
    border-color: var(--color-neutral-800);
}
.dark .fi-card, .dark .fi-section {
    background: var(--color-neutral-900);
    border-color: var(--color-neutral-800);
}
.dark .fi-table-row:hover {
    background-color: var(--color-neutral-800);
}
```

---

## DESIGN TOKENS — SCHEMA JSON

Ler `references/design-token-schema.md` para o schema completo.
O schema inclui: colors (palettes + semantic + surface), typography (fonts + scale + weights),
spacing, borderRadius, shadows, transitions, zIndex, breakpoints.

---

## REGRAS DE ENTREGA

Após gerar o kit, apresentar o resultado assim:

```
✅ Kit [TALL Stack / Filament v5 / Híbrido] gerado!

🎨 DNA Visual
   Paleta: primary #___ · secondary #___ · accent #___
   Fontes: display "<fonte>" · body "<fonte>"
   Tom: [tom visual] · Mood: [mood]

📦 Componentes
   [N] componentes Blade · [M] Livewire · [K] marketing
   [lista por categoria]

✨ Vibe Motion
   [N] animações CSS · [M] interações Alpine
   [lista dos efeitos aplicados]

📁 Arquivos gerados:
   [lista de arquivos]

O que deseja fazer?
[1] 💾 Salvar todos os arquivos
[2] 🚀 Ver guia de instalação
[3] 👀 Pré-visualizar um componente específico
[4] 🎨 Ajustar tokens ou estética
[5] 🔄 Gerar kit para outro destino
```

---

## REFERÊNCIAS INTERNAS

Leia quando necessário — cada arquivo tem instruções específicas:

- `references/kit-tall-stack.md` → Padrões completos de componentes Blade/Livewire/Alpine
- `references/kit-filament-v5.md` → CSS hooks, PanelProvider, Schemas, patterns Filament v5
- `references/kit-hybrid.md` → Tokens compartilhados, bridge entre TALL e Filament
- `references/design-token-schema.md` → Schema JSON canônico de tokens
- `references/qualification-questions.md` → Roteiro completo de qualificação por destino
- `references/motion-patterns.md` → Catálogo de animações CSS e Alpine.js
- `references/aesthetic-library.md` → Referência de estilos visuais e anti-patterns
