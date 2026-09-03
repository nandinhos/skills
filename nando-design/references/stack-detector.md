# Stack Detector

> Como identificar automaticamente a stack de qualquer projeto Laravel TALL.

## Passo a Passo (Ordem Obrigatória)

### 1. composer.json — Versões Core

```bash
cat composer.json | grep -E '"laravel|livewire|filament'
```

Result typical:
```json
"laravel/framework": "^12.0",
"livewire/livewire": "^4.0",
"filament/filament": "^4.0",
```

### 2. package.json — Frontend

```bash
cat package.json | grep -E '"tailwind|alpine|vite'
```

Result typical:
```json
"tailwindcss": "^4.0",
"alpinejs": "^3.14",
"laravel-vite-plugin": "^0.12"
```

### 3. CSS e Design Tokens

```bash
# Onde estão os arquivos CSS?
find . -name "*.css" -not -path "./node_modules/*" 2>/dev/null

# Tailwind config?
find . -name "tailwind.config.*" 2>/dev/null

# Verificar CSS principal
cat resources/css/app.css 2>/dev/null | head -80
```

**Tailwind v4** usa `@theme` inline no CSS:
```css
@import "tailwindcss";
@theme {
  --color-primary: #B2F142;
  --color-dark: #0D0D0D;
}
```

**Tailwind v3** usa `tailwind.config.js`:
```js
module.exports = {
  theme: {
    extend: { colors: { primary: '#B2F142' } }
  }
}
```

### 4. Estrutura de Views

```bash
# Blade components
find resources/views -name "*.blade.php" | head -20

# Components registrados
ls -la app/View/Components/ 2>/dev/null

# Livewire components
ls -la app/Livewire/ 2>/dev/null

# Filament resources
ls -la app/Filament/ 2>/dev/null
```

### 5. Ícones do Projeto

```bash
# Procurar imports de ícone
grep -r "phosphor\|heroicon\|lucide" resources/views/ --include="*.blade.php" | head -10
grep -r "@import" resources/css/app.css | head -10
```

### 6. Framework JS

```bash
# Verificar se usa Alpine via Livewire
grep -r "Alpine" app/Livewire/ --include="*.php" 2>/dev/null | head -5

# Verificar Vite/Asset build
cat vite.config.js 2>/dev/null || cat vite.config.ts 2>/dev/null
```

---

## Output Padrão do Detect

Após rodar todos os comandos, produzir:

```
## Stack Detectada

| Pacote | Versão | Context7 Library ID |
|--------|--------|--------------------|
| Laravel | v12 | /laravel/docs |
| Livewire | v4 | /websites/livewire_laravel_4_x |
| Filament | v4 (beta) | /filamentphp/filament |
| Tailwind CSS | v4 | /websites/tw_icebreaker_top |
| Alpine.js | v3.14 | /websites/alpinejs |

## Design System

- Tokens em: resources/css/app.css (@theme inline)
- Ícones: Phosphor Icons
- Fonte: Inter (via @fontsource/inter)

## Components Existentes

- Blade: resources/views/components/
- Livewire: app/Livewire/
- Filament: app/Filament/

## Padrões do Projeto

- Nomeclatura: kebab-case (contract-card.blade.php)
- Composables: não detectado / uso de trait
- Dark mode: .dark class selector
```

---

## Detecção de Stack TALL Vazia

Se ao rodar `ls app/Livewire/` e `ls app/Filament/` ambos voltarem vazios:

```
Stack detectada:
- Laravel: vXX (detectado em composer.json)
- Livewire: não detectado (ausente em composer.json)
- Filament: não detectado (ausente em composer.json)
- Tailwind CSS: vXX (detectado em package.json)
- Alpine.js: não detectado

→ Abordagem: Blade components + Vanilla JS + Tailwind
→ NÃO assumir Livewire se não estiver no composer.json
→ NÃO assumir Filament se não estiver no composer.json
```

---

## Casos Particulares

### Projeto usa Inertia (React/Vue)?

```bash
grep -r "inertia" composer.json package.json 2>/dev/null
```

Se detectado:
- NÃO usar Blade components
- Abordagem: React/Vue components via Inertia
- Tailwind ainda se aplica

### Projeto usa pure Blade + Vite (sem Livewire)?

```bash
grep -r "livewire" composer.json 2>/dev/null
# Se vazio → pure Blade
```

Se pure Blade:
- Componentes em `resources/views/components/`
- Alpine.js para reatividade se necessário
- Sem Livewire = sem `wire:` directives

### Projeto usa Filament + Livewire coexistente?

Ambos detectados → coexistência normal. Filament para admin, Livewire para páginas customizadas.

---

## Resumo de Comandos

```bash
# Tudo de uma vez
composer.json && package.json && find resources/views -name "*.blade.php" | head -10 && ls app/Livewire/ 2>/dev/null && ls app/Filament/ 2>/dev/null && find . -name "tailwind.config.*" 2>/dev/null && cat resources/css/app.css 2>/dev/null | grep -E "@theme|@layer" | head -20
```

Esse comando único já dá 80% do que precisa.
