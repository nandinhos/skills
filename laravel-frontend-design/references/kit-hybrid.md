# Kit Híbrido — TALL Stack + Filament v5

Quando o projeto precisa de páginas públicas (TALL) E painel admin (Filament v5)
com identidade visual unificada, usar o modo híbrido com tokens compartilhados.

---

## 1. Arquitetura de Tokens Compartilhados

```
design-system-hybrid/
├── design-system.json                  ← Manifesto unificado
├── design-system.md                    ← Documentação completa
│
├── shared/                             ← FONTE ÚNICA DE VERDADE
│   ├── design-tokens.css               ← Custom properties compartilhadas
│   └── tokens.json                     ← Tokens em JSON (para scripts)
│
├── tall/                               ← Kit TALL Stack
│   ├── resources/css/
│   │   ├── app.css                     ← @import '../shared/design-tokens.css'
│   │   └── kit-animations.css
│   ├── resources/views/components/kit/
│   ├── app/Livewire/Kit/
│   └── INSTALL-TALL.md
│
├── filament/                           ← Kit Filament v5
│   ├── resources/css/
│   │   ├── filament-theme.css          ← @import '../shared/design-tokens.css'
│   │   └── filament-tokens.css         ← Bridge: tokens → variáveis Filament
│   ├── app/Providers/Filament/
│   └── INSTALL-FILAMENT.md
│
└── INSTALL-HYBRID.md                   ← Guia unificado
```

## 2. O Arquivo Ponte (shared/design-tokens.css)

Este é o ÚNICO arquivo que define as variáveis de design. Tanto o `app.css`
do TALL Stack quanto o `filament-theme.css` do Filament importam daqui:

```css
/* shared/design-tokens.css — FONTE ÚNICA DE VERDADE */
:root {
    /* ── Cores ── */
    --color-primary-50:  #___; --color-primary-100: #___;
    --color-primary-200: #___; --color-primary-300: #___;
    --color-primary-400: #___; --color-primary-500: #___;
    --color-primary-600: #___; --color-primary-700: #___;
    --color-primary-800: #___; --color-primary-900: #___;
    --color-primary-950: #___;

    /* secondary, neutral, accent — mesma estrutura */

    --color-success: #___; --color-warning: #___;
    --color-error:   #___; --color-info:    #___;

    /* ── Tipografia ── */
    --font-display: '___', ui-sans-serif, system-ui;
    --font-body:    '___', ui-sans-serif, system-ui;
    --font-mono:    '___', ui-monospace, monospace;

    /* ── Radius ── */
    --radius-sm: 0.25rem; --radius-md: 0.375rem;
    --radius-lg: 0.5rem;  --radius-xl: 0.75rem;
    --radius-2xl: 1rem;   --radius-full: 9999px;

    /* ── Surfaces ── */
    --surface-bg:     #___; --surface-card:   #___;
    --surface-border: #___; --surface-input:  #___;
    --surface-sidebar: var(--color-neutral-50);
}

.dark {
    --surface-bg:     #___; --surface-card:   #___;
    --surface-border: #___; --surface-input:  #___;
    --surface-sidebar: var(--color-neutral-950);
}
```

## 3. Como cada kit importa os tokens

### TALL Stack (app.css)
```css
@import 'tailwindcss';
@import '../../shared/design-tokens.css';  /* ← tokens compartilhados */
@import './kit-animations.css';

@theme {
    --color-primary-500: var(--color-primary-500);
    --color-primary-600: var(--color-primary-600);
    --font-family-display: var(--font-display);
    --font-family-body: var(--font-body);
}
```

### Filament v5 (filament-theme.css)
```css
@import 'tailwindcss';
@import '../../vendor/filament/support/resources/css/index.css';
/* ... outros imports filament ... */
@variant dark (&:where(.dark, .dark *));

@import '../../shared/design-tokens.css';  /* ← mesmos tokens */

/* Bridge: tokens compartilhados → namespace Filament */
:root {
    --primary-50:  var(--color-primary-50);
    --primary-500: var(--color-primary-500);
    --primary-600: var(--color-primary-600);
}
```

## 4. Regra de Consistência

Quando um token é alterado no `shared/design-tokens.css`:
- O TALL Stack reflete automaticamente via CSS variables
- O Filament reflete automaticamente via CSS variables + bridge
- **Nenhuma duplicação de valores** — tudo vem da fonte única

## 5. Guia de Instalação Híbrido

1. Copiar `shared/design-tokens.css` → `resources/shared/`
2. Executar instalação TALL (ver INSTALL-TALL.md), ajustando paths de import
3. Executar instalação Filament (ver INSTALL-FILAMENT.md), ajustando paths de import
4. Verificar que ambos importam do mesmo `design-tokens.css`
5. Build: `npm run build && php artisan filament:assets && php artisan view:clear`
6. Testar: navegar entre páginas públicas e painel admin, confirmar consistência visual

## 6. Mensagem de Entrega Híbrido

```
✅ Kit Híbrido gerado!

🔗 Tokens compartilhados: <N> cores · <fontes>
   → Uma única fonte de verdade para páginas E painel

🎨 TALL Stack (páginas públicas):
   → <N> componentes Blade · <M> Livewire · <K> marketing
   → app.css referencia tokens compartilhados

⚙️ Filament v5 (painel "<id>"):
   → CSS hooks premium + PanelProvider configurado
   → filament-theme.css referencia os mesmos tokens
   → Dark mode: <modo>

✨ Vibe Motion:
   → <N> animações CSS (apenas TALL Stack)
   → Filament: transitions premium via CSS hooks

📁 Estrutura: tall/ · filament/ · shared/ (tokens unificados)
```
