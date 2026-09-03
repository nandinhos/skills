# Design Token Schema — Laravel Design System

Este arquivo define a estrutura JSON canônica de todos os tokens de design.
É o contrato entre a extração (scripts) e a geração (templates/build).

---

## Schema Completo: `design-tokens.json`

```json
{
  "$schema": "laravel-design-system/v1",
  "meta": {
    "project": "string",
    "version": "semver",
    "generated_at": "ISO8601",
    "source": "tailwind | stitch | combined",
    "laravel_version": "12.x",
    "livewire_version": "4.x",
    "tailwind_version": "3.x | 4.x"
  },
  "tokens": {
    "colors": {
      "primary":   { "50":"#f0f9ff","100":"#e0f2fe","200":"#bae6fd","300":"#7dd3fc","400":"#38bdf8","500":"#0ea5e9","600":"#0284c7","700":"#0369a1","800":"#075985","900":"#0c4a6e","950":"#082f49" },
      "secondary": { "50":"#","100":"#","200":"#","300":"#","400":"#","500":"#","600":"#","700":"#","800":"#","900":"#" },
      "neutral":   { "50":"#","100":"#","200":"#","300":"#","400":"#","500":"#","600":"#","700":"#","800":"#","900":"#" },
      "semantic": {
        "success": { "light": "#", "default": "#", "dark": "#" },
        "warning": { "light": "#", "default": "#", "dark": "#" },
        "error":   { "light": "#", "default": "#", "dark": "#" },
        "info":    { "light": "#", "default": "#", "dark": "#" }
      },
      "surface": {
        "background": "#",
        "foreground": "#",
        "card":       "#",
        "border":     "#",
        "input":      "#",
        "muted":      "#"
      }
    },
    "typography": {
      "fonts": {
        "sans":    ["Inter", "ui-sans-serif", "system-ui"],
        "mono":    ["JetBrains Mono", "ui-monospace"],
        "display": ["Cal Sans", "Inter"]
      },
      "scale": {
        "xs":   { "size": "0.75rem",  "lineHeight": "1rem" },
        "sm":   { "size": "0.875rem", "lineHeight": "1.25rem" },
        "base": { "size": "1rem",     "lineHeight": "1.5rem" },
        "lg":   { "size": "1.125rem", "lineHeight": "1.75rem" },
        "xl":   { "size": "1.25rem",  "lineHeight": "1.75rem" },
        "2xl":  { "size": "1.5rem",   "lineHeight": "2rem" },
        "3xl":  { "size": "1.875rem", "lineHeight": "2.25rem" },
        "4xl":  { "size": "2.25rem",  "lineHeight": "2.5rem" }
      },
      "weights": {
        "light":    300,
        "normal":   400,
        "medium":   500,
        "semibold": 600,
        "bold":     700,
        "extrabold":800
      }
    },
    "spacing": {
      "px": "1px",
      "0":  "0",
      "0.5":"0.125rem",
      "1":  "0.25rem",
      "1.5":"0.375rem",
      "2":  "0.5rem",
      "2.5":"0.625rem",
      "3":  "0.75rem",
      "4":  "1rem",
      "5":  "1.25rem",
      "6":  "1.5rem",
      "8":  "2rem",
      "10": "2.5rem",
      "12": "3rem",
      "16": "4rem",
      "20": "5rem",
      "24": "6rem",
      "32": "8rem"
    },
    "borderRadius": {
      "none":  "0",
      "sm":    "0.125rem",
      "DEFAULT":"0.25rem",
      "md":    "0.375rem",
      "lg":    "0.5rem",
      "xl":    "0.75rem",
      "2xl":   "1rem",
      "3xl":   "1.5rem",
      "full":  "9999px"
    },
    "shadows": {
      "sm":   "0 1px 2px 0 rgb(0 0 0 / 0.05)",
      "DEFAULT":"0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1)",
      "md":   "0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1)",
      "lg":   "0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1)",
      "xl":   "0 20px 25px -5px rgb(0 0 0 / 0.1), 0 8px 10px -6px rgb(0 0 0 / 0.1)",
      "inner":"inset 0 2px 4px 0 rgb(0 0 0 / 0.05)"
    },
    "transitions": {
      "fast":   "150ms cubic-bezier(0.4, 0, 0.2, 1)",
      "normal": "250ms cubic-bezier(0.4, 0, 0.2, 1)",
      "slow":   "350ms cubic-bezier(0.4, 0, 0.2, 1)"
    },
    "zIndex": {
      "auto":    "auto",
      "0":       "0",
      "10":      "10",
      "20":      "20",
      "30":      "30",
      "40":      "40",
      "50":      "50",
      "dropdown":"100",
      "sticky":  "200",
      "modal":   "300",
      "popover": "400",
      "toast":   "500"
    },
    "breakpoints": {
      "sm":  "640px",
      "md":  "768px",
      "lg":  "1024px",
      "xl":  "1280px",
      "2xl": "1536px"
    }
  }
}
```

---

## Schema: `component-catalog.json`

```json
{
  "meta": {
    "total_components": 0,
    "categories": [],
    "generated_at": "ISO8601"
  },
  "components": [
    {
      "name": "string",
      "category": "layout|forms|feedback|navigation|data|actions|overlays|media",
      "type": "blade|livewire|blade+livewire",
      "file": "relative/path/to/file.blade.php",
      "livewire_class": "App\\Livewire\\Components\\ClassName",
      "props": [
        {
          "name": "string",
          "type": "string|boolean|integer|array|null",
          "required": false,
          "default": null,
          "description": "string"
        }
      ],
      "slots": ["default", "named_slot"],
      "variants": ["default", "primary", "secondary", "danger", "ghost"],
      "events_emitted": ["event-name"],
      "events_listened": ["event-name"],
      "wire_model_compatible": true,
      "alpine_data": null,
      "dependencies": ["other-component-name"],
      "tailwind_classes": ["class1", "class2"],
      "example_blade": "<x-forms.input label='Email' wire:model='email' />",
      "example_livewire": "<livewire:components.data-table :headers='$headers' />"
    }
  ]
}
```

---

## Schema: `design-system.json` (Manifesto Final)

Este é o arquivo que a IA orquestrada usa para instalação:

```json
{
  "$schema": "laravel-design-system/v1/manifest",
  "meta": {
    "name": "string",
    "version": "1.0.0",
    "description": "string",
    "generated_at": "ISO8601",
    "source_project": "string",
    "stack": {
      "laravel": "12.x",
      "livewire": "4.x",
      "tailwind": "3.x",
      "alpine": "3.x"
    }
  },
  "tokens": { "...": "referência ao design-tokens.json" },
  "components": { "...": "referência ao component-catalog.json" },
  "files": [
    {
      "source": "resources/views/components/forms/input.blade.php",
      "destination": "resources/views/components/forms/input.blade.php",
      "action": "copy|merge|skip",
      "conflict_strategy": "prompt|overwrite|keep_existing"
    }
  ],
  "tailwind_merge": {
    "strategy": "deep_merge",
    "preserve_existing": true,
    "new_keys": { "...": "apenas tokens novos" }
  },
  "service_provider_registrations": [
    {
      "component": "forms.input",
      "alias": "x-input"
    }
  ],
  "post_install_commands": [
    "npm run build",
    "php artisan view:clear"
  ]
}
```

---

## Regras de Extração

### Hierarquia de prioridade de fontes de cores:
1. `tailwind.config.js` → `theme.extend.colors` (mais específico)
2. `tailwind.config.js` → `theme.colors` (base)
3. `resources/css/app.css` → `@layer base` → variáveis CSS
4. Frequência de uso nas classes Blade (heurística)

### Nomenclatura canônica de tokens:
- Cores: `{palette}-{shade}` → `primary-500`, `neutral-100`
- Semânticas: `{context}-{variant}` → `error-light`, `success-default`
- Espaçamentos: manter escala numérica Tailwind
- Componentes: `kebab-case` → `stat-card`, `icon-button`
