#!/usr/bin/env python3
"""
build_package.py — Monta o pacote completo do Design System a partir dos JSONs extraídos
Laravel Design System Skill — Fase 3: Geração

Uso:
    python build_package.py \
        --tokens tokens.json \
        --components components.json \
        --livewire livewire.json \
        --output ./design-system-output \
        --project-name "MeuProjeto" \
        --version "1.0.0"
"""

import json
import argparse
import shutil
from pathlib import Path
from datetime import datetime


# ─────────────────────────────────────────────
# GERADORES DE ARQUIVO
# ─────────────────────────────────────────────

def generate_tailwind_config(tokens: dict) -> str:
    """Gera tailwind.config.js com todos os tokens extraídos."""
    t = tokens.get("tokens", {})
    colors = t.get("colors", {})
    fonts = t.get("typography", {}).get("fonts", {})
    sizes = t.get("typography", {}).get("scale", {})
    radii = t.get("borderRadius", {})
    shadows = t.get("shadows", {})
    plugins = t.get("plugins", [])

    def dict_to_js(d, indent=8):
        if not d:
            return "{}"
        lines = []
        for k, v in d.items():
            key = f"'{k}'" if not k.isidentifier() or k[0].isdigit() else k
            if isinstance(v, dict):
                lines.append(f"{' '*indent}{key}: {dict_to_js(v, indent+2)},")
            elif isinstance(v, list):
                items = ", ".join(f"'{i}'" for i in v)
                lines.append(f"{' '*indent}{key}: [{items}],")
            else:
                lines.append(f"{' '*indent}{key}: '{v}',")
        return "{\n" + "\n".join(lines) + f"\n{' '*(indent-2)}}}"

    plugins_str = ""
    if plugins:
        plugins_str = "\n  " + ",\n  ".join([f"require('{p}')" for p in plugins]) + ","

    return f"""/** @type {{import('tailwindcss').Config}} */
// Gerado pelo Laravel Design System Skill
// Não edite manualmente — use o design system para atualizar tokens

module.exports = {{
  content: [
    './resources/**/*.blade.php',
    './resources/**/*.js',
    './app/Livewire/**/*.php',
  ],
  theme: {{
    extend: {{
      colors: {dict_to_js(colors, 8)},
      fontFamily: {dict_to_js(fonts, 8)},
      fontSize: {dict_to_js(sizes, 8)},
      borderRadius: {dict_to_js(radii, 8)},
      boxShadow: {dict_to_js(shadows, 8)},
    }},
  }},
  plugins: [{plugins_str}
  ],
}};
"""


def generate_design_tokens_css(tokens: dict) -> str:
    """Gera CSS com custom properties para todos os tokens."""
    t = tokens.get("tokens", {})
    colors = t.get("colors", {})
    fonts = t.get("typography", {}).get("fonts", {})

    lines = ["/* Gerado pelo Laravel Design System Skill */", ":root {"]

    # Cores
    lines.append("  /* Colors */")
    for palette, shades in colors.items():
        if palette == "semantic":
            for name, values in shades.items():
                if isinstance(values, dict):
                    for variant, hex_val in values.items():
                        if hex_val:
                            lines.append(f"  --color-{name}-{variant}: {hex_val};")
                else:
                    lines.append(f"  --color-{name}: {values};")
        elif isinstance(shades, dict):
            for shade, hex_val in shades.items():
                if hex_val:
                    lines.append(f"  --color-{palette}-{shade}: {hex_val};")
        else:
            lines.append(f"  --color-{palette}: {shades};")

    # Fonts
    lines.append("\n  /* Typography */")
    for family, stack in fonts.items():
        stack_str = ", ".join(stack)
        lines.append(f'  --font-{family}: {stack_str};')

    lines.append("}")
    return "\n".join(lines)


def generate_app_css(tokens: dict) -> str:
    """Gera app.css base com @layer components para os componentes mais comuns."""
    t = tokens.get("tokens", {})
    colors = t.get("colors", {})
    primary = colors.get("primary", {})
    primary_500 = primary.get("500", "#0ea5e9") if isinstance(primary, dict) else "#0ea5e9"
    primary_600 = primary.get("600", "#0284c7") if isinstance(primary, dict) else "#0284c7"

    return f"""@import 'tailwindcss/base';
@import 'tailwindcss/components';
@import 'tailwindcss/utilities';
@import './design-tokens.css';

/* ─────────────────────────────────────
   Design System — Componentes Base
   Gerado pelo Laravel Design System Skill
   ───────────────────────────────────── */

@layer components {{

  /* Buttons */
  .btn {{
    @apply inline-flex items-center justify-center px-4 py-2 rounded-md text-sm font-medium
           transition-colors focus:outline-none focus:ring-2 focus:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed;
  }}
  .btn-primary   {{ @apply btn bg-primary-600 text-white hover:bg-primary-700 focus:ring-primary-500; }}
  .btn-secondary {{ @apply btn bg-neutral-100 text-neutral-700 hover:bg-neutral-200 focus:ring-neutral-400; }}
  .btn-ghost     {{ @apply btn bg-transparent text-neutral-600 hover:bg-neutral-100; }}
  .btn-danger    {{ @apply btn bg-red-600 text-white hover:bg-red-700 focus:ring-red-500; }}

  /* Forms */
  .form-input {{
    @apply w-full rounded-md border border-neutral-300 px-3 py-2 text-sm text-neutral-900
           placeholder:text-neutral-400 focus:outline-none focus:ring-2 focus:ring-primary-500
           focus:border-primary-500 disabled:bg-neutral-50 disabled:text-neutral-400;
  }}
  .form-label {{
    @apply block text-sm font-medium text-neutral-700 mb-1;
  }}
  .form-error {{
    @apply mt-1 text-xs text-red-600;
  }}
  .form-helper {{
    @apply mt-1 text-xs text-neutral-500;
  }}

  /* Cards */
  .card {{
    @apply bg-white rounded-lg border border-neutral-200 shadow-sm;
  }}
  .card-header {{
    @apply px-6 py-4 border-b border-neutral-200;
  }}
  .card-body {{
    @apply px-6 py-4;
  }}
  .card-footer {{
    @apply px-6 py-4 border-t border-neutral-200 bg-neutral-50 rounded-b-lg;
  }}

  /* Badges */
  .badge {{
    @apply inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium;
  }}
  .badge-primary {{ @apply badge bg-primary-100 text-primary-800; }}
  .badge-success {{ @apply badge bg-green-100 text-green-800; }}
  .badge-warning {{ @apply badge bg-yellow-100 text-yellow-800; }}
  .badge-error   {{ @apply badge bg-red-100 text-red-800; }}
  .badge-neutral {{ @apply badge bg-neutral-100 text-neutral-700; }}

  /* Alerts */
  .alert {{
    @apply flex items-start gap-3 rounded-md p-4 text-sm;
  }}
  .alert-info    {{ @apply alert bg-blue-50 text-blue-800 border border-blue-200; }}
  .alert-success {{ @apply alert bg-green-50 text-green-800 border border-green-200; }}
  .alert-warning {{ @apply alert bg-yellow-50 text-yellow-800 border border-yellow-200; }}
  .alert-error   {{ @apply alert bg-red-50 text-red-800 border border-red-200; }}

}}
"""


def generate_documentation(
    project_name: str,
    version: str,
    tokens: dict,
    components: dict,
    livewire: dict,
) -> str:
    """Gera o arquivo design-system.md com documentação completa."""
    now = datetime.now().strftime("%d/%m/%Y %H:%M")
    blade_comps = components.get("components", [])
    livewire_comps = livewire.get("components", [])
    t = tokens.get("tokens", {})
    colors = t.get("colors", {})

    lines = [
        f"# Design System: {project_name}",
        "",
        f"**Versão**: {version}  ",
        f"**Gerado em**: {now}  ",
        f"**Stack**: Laravel 12 · Livewire 4 · Tailwind CSS · Alpine.js 3",
        "",
        "---",
        "",
        "## Índice",
        "",
        "1. [Design Tokens](#design-tokens)",
        "2. [Componentes Blade](#componentes-blade)",
        "3. [Componentes Livewire](#componentes-livewire)",
        "4. [Padrões de Uso](#padrões-de-uso)",
        "5. [Instalação](#instalação)",
        "",
        "---",
        "",
        "## Design Tokens",
        "",
        "### Paleta de Cores",
        "",
    ]

    for palette_name, shades in colors.items():
        if palette_name == "semantic":
            lines.append("### Cores Semânticas")
            lines.append("")
            for name, values in shades.items():
                if isinstance(values, dict):
                    lines.append(f"- **{name}**: light: `{values.get('light','')}` · default: `{values.get('default','')}` · dark: `{values.get('dark','')}`")
            lines.append("")
        elif isinstance(shades, dict):
            lines.append(f"#### `{palette_name}`")
            shade_items = [f"`{k}`: `{v}`" for k, v in list(shades.items())[:6]]
            lines.append("  " + " · ".join(shade_items))
            lines.append("")

    # Componentes Blade por categoria
    lines += ["---", "", "## Componentes Blade", ""]
    categories = {}
    for comp in blade_comps:
        cat = comp.get("category", "misc")
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(comp)

    for cat, comps in sorted(categories.items()):
        lines.append(f"### {cat.title()}")
        lines.append("")
        for comp in comps:
            lines.append(f"#### `<x-{cat}.{comp['name']}>`")
            lines.append("")
            if comp.get("props"):
                lines.append("**Props:**")
                lines.append("")
                lines.append("| Prop | Tipo | Required | Default |")
                lines.append("|------|------|----------|---------|")
                for p in comp["props"]:
                    req = "✅" if p["required"] else "—"
                    default = f"`{p['default']}`" if p["default"] is not None else "—"
                    lines.append(f"| `{p['name']}` | `{p['type']}` | {req} | {default} |")
                lines.append("")
            if comp.get("slots"):
                lines.append(f"**Slots**: {', '.join([f'`{s}`' for s in comp['slots']])}")
                lines.append("")
            if comp.get("variants"):
                lines.append(f"**Variantes**: {', '.join([f'`{v}`' for v in comp['variants']])}")
                lines.append("")
            lines.append("**Uso:**")
            lines.append("")
            lines.append(f"```blade")
            lines.append(comp.get("example_blade", f"<x-{cat}.{comp['name']} />"))
            lines.append("```")
            lines.append("")

    # Componentes Livewire
    lines += ["---", "", "## Componentes Livewire", ""]
    for comp in livewire_comps:
        lines.append(f"### `{comp['name']}`")
        lines.append("")
        lines.append(f"**Classe**: `{comp['namespace']}`  ")
        lines.append(f"**View**: `{comp['view']}`")
        lines.append("")
        if comp.get("traits"):
            caps = [t["capability"] for t in comp["traits"]]
            lines.append(f"**Funcionalidades**: {', '.join(caps)}")
            lines.append("")
        if comp.get("public_properties"):
            lines.append("**Props / Estado:**")
            lines.append("")
            lines.append("| Propriedade | Tipo | Default | Notas |")
            lines.append("|-------------|------|---------|-------|")
            for p in comp["public_properties"]:
                notes = []
                if p.get("locked"):   notes.append("🔒 locked")
                if p.get("in_url"):   notes.append("🔗 url")
                if p.get("modelable"): notes.append("🔄 modelable")
                lines.append(f"| `${p['name']}` | `{p['type']}` | `{p['default']}` | {', '.join(notes) or '—'} |")
            lines.append("")
        if comp.get("events_emitted"):
            lines.append(f"**Eventos emitidos**: {', '.join([f'`{e}`' for e in comp['events_emitted']])}")
            lines.append("")
        if comp.get("events_listened"):
            lines.append(f"**Eventos escutados**: {', '.join([f'`{e}`' for e in comp['events_listened']])}")
            lines.append("")
        lines.append("**Uso:**")
        lines.append("```blade")
        lines.append(comp.get("example_livewire", f"<livewire:{comp['name'].lower()} />"))
        lines.append("```")
        lines.append("")

    lines += [
        "---",
        "",
        "## Instalação",
        "",
        "Este design system é instalado via IA orquestrada. Consulte `INSTALL.md` para detalhes.",
        "",
        "```bash",
        "# Após a IA orquestrada copiar os arquivos:",
        "npm run build",
        "php artisan view:clear",
        "php artisan config:clear",
        "```",
    ]

    return "\n".join(lines)


def generate_install_guide(project_name: str, version: str) -> str:
    return f"""# Guia de Instalação — {project_name} Design System v{version}

## Pré-requisitos

- Laravel 12.x
- Livewire 4.x
- Tailwind CSS 3.x ou 4.x
- Alpine.js 3.x
- Node.js 20+

## Instalação via IA Orquestrada (recomendada)

A IA orquestrada lê o `design-system.json` e instala automaticamente:

1. Copiar componentes Blade para `resources/views/components/`
2. Copiar componentes Livewire para `app/Livewire/Components/`
3. Mesclar `tailwind.config.js` com tokens do design system
4. Adicionar imports em `resources/css/app.css`
5. Registrar componentes no `AppServiceProvider`

## Pós-instalação

```bash
# Compilar assets
npm run build

# Limpar caches
php artisan view:clear
php artisan config:clear
```

## Registro manual de componentes

Se necessário, adicione ao `AppServiceProvider::boot()`:

```php
use Illuminate\\Support\\Facades\\Blade;

Blade::componentNamespace('App\\\\View\\\\Components', 'ds');
```

## Verificação

```bash
# Verificar instalação
php artisan tinker --execute="echo 'OK';"

# Listar componentes registrados
php artisan view:cache
```

## Conflitos comuns

| Conflito | Solução |
|----------|---------|
| Token de cor já existe | Renomear com prefixo `ds-` |
| Componente com mesmo nome | Usar namespace `x-ds::` |
| Tailwind plugin duplicado | Ignorar — o merge já deduplica |
"""


def generate_manifest(
    project_name: str,
    version: str,
    tokens: dict,
    components: dict,
    livewire: dict,
) -> dict:
    """Gera o design-system.json (manifesto para IA orquestrada)."""
    blade_comps = components.get("components", [])
    livewire_comps = livewire.get("components", [])

    files = []
    for comp in blade_comps:
        files.append({
            "source":            f"resources/views/components/{comp['file']}",
            "destination":       f"resources/views/components/{comp['file']}",
            "action":            "copy",
            "conflict_strategy": "prompt",
        })

    for comp in livewire_comps:
        files.append({
            "source":            f"app/Livewire/{comp['file']}",
            "destination":       f"app/Livewire/Components/{comp['file']}",
            "action":            "copy",
            "conflict_strategy": "prompt",
        })

    return {
        "$schema":     "laravel-design-system/v1/manifest",
        "name":        project_name,
        "version":     version,
        "generated_at": datetime.now().isoformat(),
        "stack": {
            "laravel":  "12.x",
            "livewire": "4.x",
            "tailwind": tokens.get("meta", {}).get("tailwind_version", "3.x"),
            "alpine":   "3.x",
        },
        "summary": {
            "blade_components":   len(blade_comps),
            "livewire_components": len(livewire_comps),
            "color_palettes":     len(tokens.get("tokens", {}).get("colors", {})),
        },
        "tokens":     tokens,
        "components": components,
        "livewire":   livewire,
        "files":      files,
        "tailwind_merge": {
            "strategy":          "deep_merge",
            "preserve_existing": True,
        },
        "post_install_commands": [
            "npm run build",
            "php artisan view:clear",
            "php artisan config:clear",
        ],
    }


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Montar pacote de Design System")
    parser.add_argument("--tokens",       default="tokens.json")
    parser.add_argument("--components",   default="components.json")
    parser.add_argument("--livewire",     default="livewire.json")
    parser.add_argument("--output",       default="./design-system-output")
    parser.add_argument("--project-name", default="LaravelProject")
    parser.add_argument("--version",      default="1.0.0")
    args = parser.parse_args()

    # Carregar JSONs
    def load(path, default):
        p = Path(path)
        if not p.exists():
            return default
        try:
            text = p.read_text().strip()
            return json.loads(text) if text else default
        except (json.JSONDecodeError, Exception):
            return default

    tokens     = load(args.tokens, {})
    components = load(args.components, {"components": []})
    livewire   = load(args.livewire, {"components": []})

    # Criar estrutura de output
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    (out / "resources" / "css").mkdir(parents=True, exist_ok=True)
    (out / "resources" / "views" / "components").mkdir(parents=True, exist_ok=True)
    (out / "app" / "Livewire" / "Components").mkdir(parents=True, exist_ok=True)

    print(f"🏗️  Gerando design system: {args.project_name} v{args.version}")

    # Gerar arquivos
    files_to_write = {
        "tailwind.config.js":              generate_tailwind_config(tokens),
        "resources/css/design-tokens.css": generate_design_tokens_css(tokens),
        "resources/css/app.css":           generate_app_css(tokens),
        "design-system.md":                generate_documentation(
            args.project_name, args.version, tokens, components, livewire
        ),
        "INSTALL.md":                      generate_install_guide(args.project_name, args.version),
        "CHANGELOG.md":                    f"# Changelog\n\n## v{args.version} — {datetime.now().strftime('%Y-%m-%d')}\n\n- Geração inicial do design system\n",
    }

    for filename, content in files_to_write.items():
        filepath = out / filename
        filepath.parent.mkdir(parents=True, exist_ok=True)
        filepath.write_text(content, encoding="utf-8")
        print(f"  ✅ {filename}")

    # Manifesto JSON (para IA orquestrada)
    manifest = generate_manifest(args.project_name, args.version, tokens, components, livewire)
    manifest_path = out / "design-system.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    print(f"  ✅ design-system.json (manifesto para IA)")

    print(f"\n✨ Pacote gerado em: {out.resolve()}")
    blade_count = len(components.get("components", []))
    livewire_count = len(livewire.get("components", []))
    print(f"   📦 {blade_count} componentes Blade + {livewire_count} Livewire")


if __name__ == "__main__":
    main()
