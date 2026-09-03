# Design Tokens Guide

> Como extrair e usar design tokens de qualquer projeto.

## O Que São Design Tokens

Design tokens são os valores atômicos do design: cores, espacamentos, raios de borda, sombras, tipografia. Expostos como CSS variables, eles garantem consistência visual.

## Como Extrair Tokens

### Passo 1: Encontrar Onde Estão

```bash
# Tailwind v4 — tokens inline no CSS
grep -E "@theme|@layer|@custom-variant" resources/css/app.css

# Tailwind v3 — tailwind.config.js
cat tailwind.config.js

# Ambos
cat resources/css/app.css | head -60
```

### Passo 2: Ler Cores

```bash
# CSS variables de cor
grep -E "--color-" resources/css/app.css

# Tailwind config colors
grep -A 20 "colors:" tailwind.config.js 2>/dev/null
```

Output típico:
```css
--color-primary: #B2F142;
--color-dark: #0D0D0D;
--color-light: #F9F9F9;
--color-border-gray: #EFEFEF;
```

### Passo 3: Ler Tipografia

```bash
grep -E "font-|text-|tracking-" resources/css/app.css
grep -E "fontFamily|fontWeight|fontSize" tailwind.config.js 2>/dev/null
```

Output típico:
```css
--font-sans: 'Inter', ui-sans-serif, system-ui, sans-serif;
```

### Passo 4: Ler Espacamentos e Radius

```bash
grep -E "--spacing|--radius|--shadow" resources/css/app.css
```

### Passo 5: Ler Custom Utilities

```bash
grep -E "@utility" resources/css/app.css
```

Output típico:
```css
@utility text-neon {
    color: var(--color-primary);
    text-shadow: 0 0 8px rgba(178, 241, 66, 0.6);
}
```

---

## Classes Tailwind para Usar

### Cores do Projeto

| Token CSS | Classe Tailwind | Hex |
|-----------|-----------------|-----|
| `--color-primary` | `bg-primary` `text-primary` `border-primary` | #B2F142 |
| `--color-dark` | `bg-dark` `text-dark` | #0D0D0D |
| `--color-light` | `bg-light` `text-light` | #F9F9F9 |

### Cores Genéricas (Fallback)

Se o projeto não tem token específico:

| Classe | Uso |
|--------|-----|
| `text-zinc-500` | Texto secundário |
| `bg-zinc-100` | Background sutil |
| `border-zinc-200` | Bordas sutis |
| `text-zinc-900` | Texto principal |

### Radii

| Token | Classe Tailwind |
|-------|----------------|
| `--radius-2xl` | `rounded-2xl` |
| `--radius-3xl` | `rounded-3xl` |
| `--radius-4xl` | `rounded-4xl` |

### Sombras

| Classe | Uso |
|--------|-----|
| `shadow-sm` | Cards, elementos pequenos |
| `shadow-md` | Dropdowns, modais |
| `shadow-lg` | Modais grandes |

---

## Como Criar Novos Tokens (para o Design System)

### No Tailwind v4 (CSS)

```css
@utility text-neon {
    color: var(--color-primary);
    text-shadow: 0 0 8px rgba(178, 241, 66, 0.6);
}

@utility neon-glow {
    box-shadow: 0 0 20px -5px rgba(178, 241, 66, 0.4);
}

@utility neon-border {
    border-color: var(--color-primary);
    box-shadow: 0 0 15px -3px rgba(178, 241, 66, 0.3);
}
```

### No Tailwind v3 (config.js)

```js
module.exports = {
  theme: {
    extend: {
      colors: {
        neon: '#B2F142',
      },
      boxShadow: {
        'neon': '0 0 20px -5px rgba(178, 241, 66, 0.4)',
      }
    }
  }
}
```

---

## Regras de Uso

### ✅ CORRETO

```blade
<button class="bg-primary text-dark px-4 py-2 rounded-2xl">
    Primary Button
</button>

<div class="text-neon">Texto neon</div>

<div class="neon-border rounded-4xl p-6">
    Card com borda neon
</div>
```

### ❌ INCORRETO

```blade
{{-- Hardcoded hex fora do design system --}}
<button class="bg-[#B2F142]"> → usar bg-primary

{{-- Classe inventada --}}
<div class="text-2extra"> → não existe

{{-- SVG inline inventado --}}
<svg><path d="..."/></svg> → usar ícone do projeto
```

---

## Brand Tokens (Exemplo)

Se o usuário tiver um `brand-tokens.json`:

```json
{
  "colors": {
    "primary": "#B2F142",
    "secondary": "#6941C6",
    "neutral": {
      "900": "#0D0D0D",
      "100": "#F9F9F9"
    }
  },
  "typography": {
    "fontFamily": {
      "sans": "Inter"
    }
  },
  "spacing": {
    "2xl": "1rem",
    "3xl": "1.5rem"
  }
}
```

Usar como referência para garantir consistência entre design tools e código.
