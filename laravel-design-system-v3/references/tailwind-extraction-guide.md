# Guia de Extração Tailwind CSS

Referência para interpretar e extrair tokens de diferentes versões e configurações do Tailwind CSS.

---

## Tailwind v3 vs v4 — Diferenças na Extração

### Tailwind v3 (commonjs)
```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      colors: { primary: { 500: '#0ea5e9' } }
    }
  }
}
```
**Como detectar**: procurar `module.exports` ou ausência de `import`.

### Tailwind v4 (esm + css-first)
```css
/* app.css — tokens definidos via CSS */
@import "tailwindcss";
@theme {
  --color-primary-500: #0ea5e9;
  --font-sans: 'Inter', sans-serif;
}
```
**Como detectar**: procurar `@theme {` no CSS principal ou `import tailwindcss`.

### Estratégia do scanner:
1. Verificar extensão e sintaxe do config
2. Se v4: extrair do `@theme {}` no CSS
3. Se v3: extrair do `theme.extend` no JS

---

## Padrões de configuração comuns

### Projeto com Filament
```javascript
// tailwind.config.js
content: [
    './vendor/filament/**/*.blade.php',
    // ...
],
presets: [require('./vendor/filament/support/tailwind.config.preset')],
```
**Ação**: incluir preset Filament nos metadados, não sobrescrever cores do Filament.

### Projeto com Flowbite
```javascript
plugins: [require('flowbite/plugin')],
```
**Ação**: detectar, documentar, preservar na mesclagem.

### Projeto com shadcn/ui (portado para Laravel)
```javascript
// tailwind.config.js
theme: {
  extend: {
    colors: {
      background: "hsl(var(--background))",
      foreground: "hsl(var(--foreground))",
      primary: {
        DEFAULT: "hsl(var(--primary))",
        foreground: "hsl(var(--primary-foreground))",
      },
    }
  }
}
```
**Ação**: extrair tokens HSL e o CSS das variáveis separadamente.

---

## Extração de classes Tailwind usadas (análise de frequência)

Útil quando o config não tem tokens customizados mas o projeto usa Tailwind puro:

```python
import re
from collections import Counter

def analyze_class_usage(views_dir: Path) -> dict:
    """Analisa frequência de classes Tailwind para inferir tokens usados."""
    class_counter = Counter()
    
    for blade_file in views_dir.rglob("*.blade.php"):
        content = blade_file.read_text()
        # Extrair todas as classes
        classes = re.findall(r'class=["\']([^"\']+)["\']', content)
        for class_str in classes:
            for cls in class_str.split():
                class_counter[cls] += 1
    
    # Inferir paleta de cores mais usada
    color_pattern = re.compile(r'^(bg|text|border|ring|from|to)-(\w+)-(\d{2,3})$')
    color_usage = {}
    for cls, count in class_counter.most_common():
        m = color_pattern.match(cls)
        if m:
            color_name = m.group(2)
            shade = m.group(3)
            if color_name not in color_usage:
                color_usage[color_name] = {}
            color_usage[color_name][shade] = color_usage[color_name].get(shade, 0) + count
    
    return {
        "top_classes": dict(class_counter.most_common(50)),
        "color_usage": color_usage,
    }
```

**Uso**: se `tailwind.config.js` retornar vazio, usar esta análise para inferir quais cores são primárias.

---

## Safelist e JIT Mode

Em projetos com classes dinâmicas (geradas em PHP/Blade), verificar:

```javascript
// tailwind.config.js
safelist: [
    'bg-primary-500',
    { pattern: /bg-(red|green|blue)-(100|500|900)/ },
]
```

**Ação**: sempre incluir o safelist no manifesto para que o projeto destino compile as classes corretamente.

---

## Variáveis CSS → Tokens Tailwind

Padrão de conversão de `--variavel-css` para token Tailwind:

| CSS Custom Property | Token Tailwind | Categoria |
|---|---|---|
| `--color-primary` | `colors.primary` | color |
| `--color-primary-500` | `colors.primary.500` | color |
| `--font-sans` | `fontFamily.sans` | typography |
| `--font-size-sm` | `fontSize.sm` | typography |
| `--radius-md` | `borderRadius.md` | border |
| `--shadow-card` | `boxShadow.card` | shadow |
| `--spacing-section` | `spacing.section` | spacing |

Aplicado no `extract_tokens.py` como segunda fonte de tokens após o config JS.
