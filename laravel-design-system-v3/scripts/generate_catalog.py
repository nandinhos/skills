#!/usr/bin/env python3
"""
generate_catalog.py — Gera catálogo HTML profissional do design system TALL Stack

Uso:
  python3 generate_catalog.py \
    --tokens     tokens.json \
    --components components.json \
    --livewire   livewire.json \
    --output     catalog.html \
    --project    "Eventos Control" \
    --version    "1.0.0"

O catálogo gerado é standalone (sem servidor), com:
  - Dark mode (persiste em localStorage)
  - Busca em tempo real (Alpine.js)
  - Swatches de cor clicáveis (copiam HEX)
  - Preview ao vivo de cada componente
  - Tabela de props por componente
  - Snippet Blade com botão "Copiar"
"""

import json
import sys
import argparse
from datetime import date
from pathlib import Path
from html import escape


# ──────────────────────────────────────────────────────────
# UTILITÁRIOS
# ──────────────────────────────────────────────────────────

def slug(text: str) -> str:
    return text.lower().replace(" ", "-").replace("/", "-").replace("<", "").replace(">", "").replace(".", "-")


def badge_color_for_category(category: str) -> str:
    colors = {
        "actions": "#B2F142",
        "forms": "#60a5fa",
        "feedback": "#f59e0b",
        "data": "#a78bfa",
        "overlays": "#f472b6",
        "navigation": "#34d399",
        "layout": "#94a3b8",
    }
    return colors.get(category.lower(), "#94a3b8")


# ──────────────────────────────────────────────────────────
# GERADORES DE BLOCOS HTML
# ──────────────────────────────────────────────────────────

def color_swatch(token_name: str, hex_value: str, css_var: str, usage: str = "") -> str:
    safe_hex = escape(hex_value)
    safe_var = escape(css_var)
    safe_name = escape(token_name)
    safe_usage = escape(usage)
    return f"""
          <div class="rounded-2xl overflow-hidden border border-zinc-200 dark:border-zinc-700 cursor-pointer hover:scale-105 transition-transform group"
               title="Clique para copiar {safe_hex}"
               @click="navigator.clipboard.writeText('{safe_hex}'); toast = true; setTimeout(() => toast = false, 1500)"
               x-data="{{ toast: false }}">
            <div class="h-20 relative" style="background:{safe_hex}">
              <div x-show="toast" class="absolute inset-0 bg-black/30 flex items-center justify-center">
                <span class="text-white text-xs font-bold bg-black/50 px-2 py-1 rounded-lg">Copiado!</span>
              </div>
            </div>
            <div class="p-3 bg-white dark:bg-zinc-900">
              <div class="text-xs font-bold text-zinc-900 dark:text-zinc-100">{safe_name}</div>
              <div class="text-[10px] font-mono text-zinc-400 mt-0.5">{safe_hex}</div>
              <div class="text-[10px] text-zinc-400">{safe_var}</div>
              {"<div class='text-[9px] text-zinc-300 mt-0.5 truncate'>" + safe_usage + "</div>" if usage else ""}
            </div>
          </div>"""


def props_table_rows(props: list) -> str:
    if not props:
        return '<tr><td colspan="4" class="text-zinc-400 py-3 text-center">Nenhuma prop declarada</td></tr>'
    rows = []
    for p in props:
        name = escape(str(p.get("name", "")))
        ptype = escape(str(p.get("type", "string")))
        default = escape(str(p.get("default", "—")))
        values = escape(str(p.get("values", "—")))
        rows.append(f"""
                <tr class="border-t border-zinc-100 dark:border-zinc-800">
                  <td class="py-2 pr-4 font-mono text-primary">{name}</td>
                  <td class="py-2 pr-4 font-mono text-blue-400">{ptype}</td>
                  <td class="py-2 pr-4 font-mono text-zinc-400">'{default}'</td>
                  <td class="py-2 text-zinc-500">{values}</td>
                </tr>""")
    return "".join(rows)


def component_section(comp: dict) -> str:
    comp_name = comp.get("name", "Componente")
    comp_slug = slug(comp_name)
    comp_tag = comp.get("tag", comp_slug)
    category = comp.get("category", "geral")
    description = escape(comp.get("description", ""))
    file_path = escape(comp.get("file", ""))
    props = comp.get("props", [])
    examples = comp.get("examples", [f"<x-{comp_tag}>Conteúdo</x-{comp_tag}>"])
    preview_html = comp.get("preview_html", f'<div class="text-zinc-400 text-xs">Preview não disponível</div>')
    variants = comp.get("variants", [])
    has_variants = "true" if variants else "false"

    # Montar exemplos de código
    code_block = "\n".join(escape(ex) for ex in examples)
    raw_code = "\\n".join(ex.replace("`", "\\`") for ex in examples)

    # Variantes HTML
    variants_html = ""
    if variants:
        for v in variants:
            v_label = escape(str(v.get("label", "")))
            v_html = v.get("html", "")
            variants_html += f"""
            <div class="text-center">
              <div class="mb-2">{v_html}</div>
              <span class="text-[10px] font-mono text-zinc-400">{v_label}</span>
            </div>"""

    return f"""
      <section id="comp-{comp_slug}" class="mb-10 ds-component"
               x-show="!search || '{comp_name.lower()} {category.lower()} {comp_tag.lower()}'.includes(search)">
        <div class="flex items-start justify-between mb-3">
          <div>
            <div class="flex items-center gap-2 mb-0.5">
              <h3 class="text-sm font-bold">
                <code class="font-mono px-1.5 py-0.5 bg-zinc-100 dark:bg-zinc-800 rounded-lg text-primary">&lt;x-{escape(comp_tag)}&gt;</code>
              </h3>
              <span class="text-[10px] font-bold uppercase tracking-widest px-2 py-0.5 rounded-full bg-zinc-100 dark:bg-zinc-800 text-zinc-400">{escape(category)}</span>
            </div>
            <p class="text-xs text-zinc-400">{description}</p>
          </div>
          <span class="font-mono text-[10px] text-zinc-400 shrink-0 ml-4">components/{file_path}</span>
        </div>

        <div class="ds-preview rounded-3xl border border-zinc-200 dark:border-zinc-800 p-8 mb-2
                    flex flex-wrap items-center justify-center gap-4 min-h-24
                    bg-white dark:bg-zinc-900/40">
          {preview_html}
        </div>

        <div x-data="{{tab:'code'}}" class="rounded-2xl border border-zinc-200 dark:border-zinc-800 overflow-hidden">
          <div class="flex border-b border-zinc-200 dark:border-zinc-800 bg-zinc-50 dark:bg-zinc-900/60">
            <button @click="tab='props'"
                    :class="tab==='props' ? 'border-b-2 border-primary text-primary' : 'text-zinc-400'"
                    class="px-4 py-2 text-xs font-semibold uppercase tracking-wider transition">Props</button>
            <button @click="tab='code'"
                    :class="tab==='code' ? 'border-b-2 border-primary text-primary' : 'text-zinc-400'"
                    class="px-4 py-2 text-xs font-semibold uppercase tracking-wider transition">Código</button>
            <button x-show="{has_variants}" @click="tab='variants'"
                    :class="tab==='variants' ? 'border-b-2 border-primary text-primary' : 'text-zinc-400'"
                    class="px-4 py-2 text-xs font-semibold uppercase tracking-wider transition">Variantes</button>
          </div>

          <div x-show="tab==='props'" class="p-5 overflow-x-auto">
            <table class="w-full text-xs">
              <thead><tr class="text-left text-zinc-400">
                <th class="pb-2 pr-4 font-semibold text-[10px] uppercase tracking-wider">Prop</th>
                <th class="pb-2 pr-4 font-semibold text-[10px] uppercase tracking-wider">Tipo</th>
                <th class="pb-2 pr-4 font-semibold text-[10px] uppercase tracking-wider">Padrão</th>
                <th class="pb-2 font-semibold text-[10px] uppercase tracking-wider">Valores</th>
              </tr></thead>
              <tbody>{props_table_rows(props)}</tbody>
            </table>
          </div>

          <div x-show="tab==='code'" class="relative">
            <button @click="navigator.clipboard.writeText(`{raw_code}`)"
                    class="absolute top-3 right-3 z-10 text-[10px] font-bold uppercase tracking-wider px-2 py-1 rounded bg-zinc-700 text-zinc-300 hover:bg-zinc-600 transition">
              Copiar
            </button>
            <pre class="bg-zinc-900 text-zinc-300 p-5 pt-8 text-xs leading-relaxed overflow-x-auto rounded-b-2xl"><code>{code_block}</code></pre>
          </div>

          <div x-show="tab==='variants'" x-cloak class="p-6 flex flex-wrap gap-6 items-end">
            {variants_html}
          </div>
        </div>
      </section>"""


def livewire_section(lw: dict) -> str:
    lw_name = lw.get("name", "Componente")
    lw_slug = slug(lw_name)
    lw_tag = lw.get("tag", lw_slug)
    description = escape(lw.get("description", ""))
    lw_props = lw.get("props", [])
    lw_actions = lw.get("actions", [])

    props_rows = ""
    for p in lw_props:
        props_rows += f"""
                <tr class="border-t border-zinc-100 dark:border-zinc-800">
                  <td class="py-1.5 pr-3 font-mono text-blue-400">{escape(str(p.get('name','')))}
                    <span class="text-[10px] text-zinc-400 font-sans"> {escape(str(p.get('type','')))} </span>
                  </td>
                  <td class="py-1.5 text-zinc-400">{escape(str(p.get('default', '—')))}</td>
                </tr>"""

    actions_rows = ""
    for a in lw_actions:
        actions_rows += f"""
                <tr class="border-t border-zinc-100 dark:border-zinc-800">
                  <td class="py-1.5 pr-3 font-mono text-primary">{escape(str(a.get('name','')))}()</td>
                  <td class="py-1.5 text-zinc-400">{escape(str(a.get('description','—')))}</td>
                </tr>"""

    if not props_rows:
        props_rows = '<tr><td colspan="2" class="py-2 text-zinc-400 text-center">—</td></tr>'
    if not actions_rows:
        actions_rows = '<tr><td colspan="2" class="py-2 text-zinc-400 text-center">—</td></tr>'

    return f"""
      <section id="lw-{lw_slug}" class="mb-8 rounded-3xl border border-blue-200 dark:border-blue-900 overflow-hidden"
               x-show="!search || '{lw_name.lower()} livewire volt'.includes(search)">
        <div class="bg-blue-50 dark:bg-blue-950/50 px-6 py-4 flex items-center justify-between">
          <div>
            <code class="font-mono text-sm font-bold text-blue-700 dark:text-blue-300">&lt;livewire:{escape(lw_tag)} /&gt;</code>
            <p class="text-xs text-blue-500 dark:text-blue-400 mt-0.5">{description}</p>
          </div>
          <span class="text-[10px] font-bold uppercase tracking-widest px-2 py-1 rounded-full bg-blue-100 dark:bg-blue-900 text-blue-500">VOLT</span>
        </div>
        <div class="p-6 grid grid-cols-1 md:grid-cols-2 gap-6 bg-white dark:bg-zinc-900 text-xs">
          <div>
            <h4 class="font-bold uppercase tracking-widest text-zinc-400 text-[10px] mb-3">Propriedades Públicas</h4>
            <table class="w-full">
              <thead><tr class="text-zinc-400">
                <th class="pb-1 text-left font-medium">Nome · tipo</th>
                <th class="pb-1 text-left font-medium">Padrão</th>
              </tr></thead>
              <tbody class="divide-y divide-zinc-100 dark:divide-zinc-800">{props_rows}</tbody>
            </table>
          </div>
          <div>
            <h4 class="font-bold uppercase tracking-widest text-zinc-400 text-[10px] mb-3">Actions</h4>
            <table class="w-full">
              <thead><tr class="text-zinc-400">
                <th class="pb-1 text-left font-medium">Action</th>
                <th class="pb-1 text-left font-medium">Descrição</th>
              </tr></thead>
              <tbody class="divide-y divide-zinc-100 dark:divide-zinc-800">{actions_rows}</tbody>
            </table>
          </div>
        </div>
      </section>"""


def nav_links(items: list, prefix: str = "comp") -> str:
    links = []
    for item in items:
        item_name = item.get("name", "")
        item_slug = slug(item_name)
        tag = item.get("tag", item_slug)
        category = item.get("category", "")
        dot_color = badge_color_for_category(category)
        links.append(f"""
        <a href="#{prefix}-{item_slug}"
           class="flex items-center gap-2 px-3 py-1.5 rounded-xl text-xs text-zinc-500 dark:text-zinc-400
                  hover:bg-zinc-100 dark:hover:bg-zinc-800 hover:text-zinc-900 dark:hover:text-zinc-100 transition">
          <span class="w-1.5 h-1.5 rounded-full shrink-0" style="background:{dot_color}"></span>
          {escape(item_name)}
        </a>""")
    return "".join(links)


# ──────────────────────────────────────────────────────────
# TEMPLATE PRINCIPAL
# ──────────────────────────────────────────────────────────

def build_catalog(tokens: dict, components: list, livewire: list, project_name: str, version: str) -> str:
    today = date.today().strftime("%d/%m/%Y")
    logo_letter = project_name[0].upper() if project_name else "D"

    # Extrair cores
    colors = tokens.get("colors", {})
    primary_hex = colors.get("primary", {}).get("value", "#B2F142")
    dark_hex = colors.get("dark", {}).get("value", "#0D0D0D")
    brand_hex = colors.get("brand", {}).get("value", primary_hex)
    font_name = tokens.get("typography", {}).get("fontSans", {}).get("value", "Inter")

    # Swatches
    swatches_html = ""
    for token_name, token_data in colors.items():
        hex_val = token_data.get("value", "#000000")
        css_var = token_data.get("variable", f"--color-{token_name}")
        usage = token_data.get("usage", "")
        swatches_html += color_swatch(token_name.capitalize(), hex_val, css_var, usage)

    if not swatches_html:
        # Fallback com cores do eventos-control
        default_colors = [
            ("Primary", "#B2F142", "--color-primary", "Ação principal, CTAs"),
            ("Dark", "#0D0D0D", "--color-dark", "Texto sobre primary"),
            ("Light", "#F9F9F9", "--color-light", "Fundos claros"),
            ("Sidebar", "#0D0D0D", "--color-sidebar", "Background sidebar"),
            ("SubText", "#888888", "--color-sub-text", "Texto secundário"),
            ("Border Gray", "#EFEFEF", "--color-border-gray", "Bordas e divisores"),
        ]
        for name, hex_v, var, use in default_colors:
            swatches_html += color_swatch(name, hex_v, var, use)

    # Seções de componentes
    comp_sections_html = ""
    for comp in components:
        comp_sections_html += component_section(comp)

    # Seções Livewire
    lw_sections_html = ""
    for lw in livewire:
        lw_sections_html += livewire_section(lw)

    # Nav links
    nav_comp_links = nav_links(components, prefix="comp")
    nav_lw_links = nav_links(livewire, prefix="lw")

    # Contagens
    blade_count = len(components)
    livewire_count = len(livewire)
    token_count = len(colors) + len(tokens.get("typography", {})) + len(tokens.get("radius", {}))

    laravel_v = tokens.get("meta", {}).get("laravel_version", "12")
    livewire_v = tokens.get("meta", {}).get("livewire_version", "4")

    return f"""<!DOCTYPE html>
<html lang="pt-BR" x-data="{{ dark: localStorage.getItem('ds-theme') === 'dark' }}"
      :class="{{ 'dark': dark }}" class="scroll-smooth">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{escape(project_name)} — Design System</title>
  <script src="https://cdn.tailwindcss.com?plugins=forms,typography"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/alpinejs@3/dist/cdn.min.js"></script>
  <script>
    tailwind.config = {{
      darkMode: 'class',
      theme: {{
        extend: {{
          colors: {{
            primary: '{primary_hex}',
            dark:    '{dark_hex}',
            brand:   '{brand_hex}',
          }},
          fontFamily: {{ sans: ['{font_name}', 'ui-sans-serif', 'system-ui'] }},
          borderRadius: {{ '3xl': '1.5rem', '4xl': '2rem', '5xl': '32px' }}
        }}
      }}
    }}
  </script>
  <style>
    [x-cloak] {{ display: none !important; }}
    .ds-nav::-webkit-scrollbar {{ width: 4px; }}
    .ds-nav::-webkit-scrollbar-thumb {{ background: #d4d4d8; border-radius: 9999px; }}
    .dark .ds-nav::-webkit-scrollbar-thumb {{ background: #52525b; }}
    .ds-preview {{
      background-image: repeating-linear-gradient(45deg,transparent,transparent 10px,rgba(0,0,0,.015) 10px,rgba(0,0,0,.015) 11px);
    }}
    .dark .ds-preview {{
      background-image: repeating-linear-gradient(45deg,transparent,transparent 10px,rgba(255,255,255,.02) 10px,rgba(255,255,255,.02) 11px);
    }}
    pre code {{ white-space: pre-wrap; word-break: break-word; }}
    html {{ scroll-padding-top: 4rem; }}
  </style>
</head>
<body class="bg-zinc-50 dark:bg-zinc-950 text-zinc-900 dark:text-zinc-100 font-sans antialiased"
      x-init="$watch('dark', v => localStorage.setItem('ds-theme', v ? 'dark' : 'light'))">

  <!-- ══ TOP NAV ══ -->
  <header class="fixed top-0 inset-x-0 h-14 z-50
                 bg-white/90 dark:bg-zinc-900/90 backdrop-blur-md
                 border-b border-zinc-200 dark:border-zinc-800
                 flex items-center px-6 gap-4 justify-between">
    <div class="flex items-center gap-3">
      <div class="w-8 h-8 rounded-xl flex items-center justify-center text-dark font-black text-sm"
           style="background:{primary_hex}">{logo_letter}</div>
      <div>
        <span class="font-bold text-sm">{escape(project_name)}</span>
        <span class="text-xs text-zinc-400 ml-2">Design System</span>
      </div>
    </div>
    <div class="flex items-center gap-3">
      <div x-data="{{ q: '' }}" class="relative">
        <svg class="absolute left-3 top-1/2 -translate-y-1/2 size-3.5 text-zinc-400" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
          <path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
        </svg>
        <input x-model="q" @input="$dispatch('ds-search', {{q}})"
               placeholder="Buscar componente..." type="search"
               class="w-52 pl-8 pr-3 py-1.5 text-xs rounded-full border border-zinc-200 dark:border-zinc-700 bg-zinc-100 dark:bg-zinc-800 focus:outline-none focus:ring-2 transition"
               style="--tw-ring-color:{primary_hex}33">
      </div>
      <span class="text-[10px] font-bold uppercase tracking-widest px-2.5 py-1 rounded-full bg-zinc-100 dark:bg-zinc-800 text-zinc-400">
        v{escape(version)}
      </span>
      <button @click="dark = !dark"
              class="w-8 h-8 rounded-full border border-zinc-200 dark:border-zinc-700 flex items-center justify-center text-zinc-500 hover:text-zinc-900 dark:hover:text-zinc-100 transition-colors">
        <svg x-show="!dark" class="size-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
          <path stroke-linecap="round" stroke-linejoin="round" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z"/>
        </svg>
        <svg x-show="dark" x-cloak class="size-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
          <path stroke-linecap="round" stroke-linejoin="round" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"/>
        </svg>
      </button>
    </div>
  </header>

  <div class="flex pt-14 min-h-screen">

    <!-- ══ SIDEBAR ══ -->
    <aside class="fixed left-0 top-14 w-56 h-[calc(100vh-3.5rem)] overflow-y-auto ds-nav
                  bg-white dark:bg-zinc-900 border-r border-zinc-200 dark:border-zinc-800
                  py-5 px-3">
      <nav class="space-y-0.5 text-sm">
        <p class="text-[10px] font-bold uppercase tracking-widest text-zinc-400 px-3 py-2">Tokens</p>
        <a href="#section-colors"
           class="flex items-center gap-2 px-3 py-1.5 rounded-xl text-xs text-zinc-500 dark:text-zinc-400 hover:bg-zinc-100 dark:hover:bg-zinc-800 hover:text-zinc-900 dark:hover:text-zinc-100 transition">
          <span class="w-1.5 h-1.5 rounded-full shrink-0" style="background:{primary_hex}"></span>Cores
        </a>
        <a href="#section-typography"
           class="flex items-center gap-2 px-3 py-1.5 rounded-xl text-xs text-zinc-500 dark:text-zinc-400 hover:bg-zinc-100 dark:hover:bg-zinc-800 transition">
          <span class="w-1.5 h-1.5 rounded-full bg-blue-400 shrink-0"></span>Tipografia
        </a>

        <p class="text-[10px] font-bold uppercase tracking-widest text-zinc-400 px-3 py-2 pt-5">Componentes</p>
        {nav_comp_links}

        <p class="text-[10px] font-bold uppercase tracking-widest text-zinc-400 px-3 py-2 pt-5">Livewire</p>
        {nav_lw_links}
      </nav>
    </aside>

    <!-- ══ MAIN ══ -->
    <main class="ml-56 flex-1 px-10 py-10 max-w-5xl"
          x-data="{{ search: '' }}" @ds-search.window="search = $event.detail.q.toLowerCase()">

      <!-- HERO -->
      <div class="mb-14 pb-10 border-b border-zinc-200 dark:border-zinc-800">
        <h1 class="text-4xl font-black tracking-tight mb-1">{escape(project_name)}</h1>
        <p class="text-zinc-400 text-sm">Design System · Inventário completo de componentes e tokens visuais</p>
        <div class="flex flex-wrap gap-8 mt-8 items-start">
          <div>
            <div class="text-3xl font-black" style="color:{primary_hex}">{blade_count}</div>
            <div class="text-xs text-zinc-400 uppercase tracking-wider mt-1">Blade</div>
          </div>
          <div>
            <div class="text-3xl font-black text-blue-500">{livewire_count}</div>
            <div class="text-xs text-zinc-400 uppercase tracking-wider mt-1">Livewire</div>
          </div>
          <div>
            <div class="text-3xl font-black text-purple-400">{token_count}</div>
            <div class="text-xs text-zinc-400 uppercase tracking-wider mt-1">Tokens</div>
          </div>
          <div class="ml-auto flex items-center gap-2 text-xs text-zinc-400 bg-zinc-100 dark:bg-zinc-800 px-4 py-2 rounded-2xl self-center">
            <span class="w-2 h-2 rounded-full bg-green-400 animate-pulse"></span>
            Laravel {laravel_v} · Livewire {livewire_v} · Tailwind v4
          </div>
        </div>
      </div>

      <!-- ══ TOKENS: CORES ══ -->
      <section id="section-colors" class="mb-14"
               x-show="!search || 'cores tokens paleta colors primary brand'.includes(search)">
        <h2 class="text-xl font-bold mb-6">🎨 Tokens de Cores</h2>
        <div class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-3">
          {swatches_html}
        </div>
      </section>

      <!-- ══ TOKENS: TIPOGRAFIA ══ -->
      <section id="section-typography" class="mb-14"
               x-show="!search || 'tipografia fonte typography font texto'.includes(search)">
        <h2 class="text-xl font-bold mb-6">🔤 Tipografia</h2>
        <div class="bg-white dark:bg-zinc-900 rounded-3xl border border-zinc-200 dark:border-zinc-800 divide-y divide-zinc-100 dark:divide-zinc-800 overflow-hidden">
          <div class="flex items-baseline gap-6 px-6 py-5">
            <span class="font-mono text-[10px] text-zinc-400 w-24 shrink-0">text-4xl · black</span>
            <span class="text-4xl font-black">Título Principal</span>
          </div>
          <div class="flex items-baseline gap-6 px-6 py-5">
            <span class="font-mono text-[10px] text-zinc-400 w-24 shrink-0">text-2xl · bold</span>
            <span class="text-2xl font-bold">Heading Secundário</span>
          </div>
          <div class="flex items-baseline gap-6 px-6 py-5">
            <span class="font-mono text-[10px] text-zinc-400 w-24 shrink-0">text-lg · semibold</span>
            <span class="text-lg font-semibold">Subtítulo de Seção</span>
          </div>
          <div class="flex items-baseline gap-6 px-6 py-5">
            <span class="font-mono text-[10px] text-zinc-400 w-24 shrink-0">text-sm · normal</span>
            <span class="text-sm text-zinc-600 dark:text-zinc-400">Corpo do texto regular · fonte: {font_name}</span>
          </div>
          <div class="flex items-baseline gap-6 px-6 py-5">
            <span class="font-mono text-[10px] text-zinc-400 w-24 shrink-0">text-xs · bold · caps</span>
            <span class="text-xs font-bold uppercase tracking-widest text-zinc-400">CAPTION / LABEL / BADGE</span>
          </div>
        </div>
      </section>

      <!-- ══ COMPONENTES BLADE ══ -->
      <div class="mb-8">
        <h2 class="text-xl font-bold mb-1">⚡ Componentes Blade</h2>
        <p class="text-xs text-zinc-400">Componentes anônimos e reutilizáveis com Blade + Alpine.js</p>
      </div>

      {comp_sections_html}

      <!-- ══ COMPONENTES LIVEWIRE ══ -->
      <div class="mt-20 mb-8 pt-10 border-t border-zinc-200 dark:border-zinc-800">
        <h2 class="text-xl font-bold mb-1">🔵 Componentes Livewire</h2>
        <p class="text-xs text-zinc-400 mb-8">Componentes interativos com estado no servidor (Livewire 4 VOLT)</p>
      </div>

      {lw_sections_html}

      <!-- FOOTER -->
      <footer class="mt-24 pt-8 border-t border-zinc-200 dark:border-zinc-800 text-center pb-12">
        <p class="text-xs text-zinc-400">
          Gerado por <strong>Laravel Design System Skill</strong> ·
          {escape(project_name)} · {today}
        </p>
      </footer>

    </main>
  </div>

</body>
</html>"""


# ──────────────────────────────────────────────────────────
# MAIN
# ──────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Gera catálogo HTML do design system")
    parser.add_argument("--tokens",     required=True, help="Caminho para tokens.json")
    parser.add_argument("--components", required=True, help="Caminho para components.json")
    parser.add_argument("--livewire",   required=True, help="Caminho para livewire.json")
    parser.add_argument("--output",     required=True, help="Arquivo HTML de saída")
    parser.add_argument("--project",    default="Projeto",    help="Nome do projeto")
    parser.add_argument("--version",    default="1.0.0",      help="Versão do design system")
    args = parser.parse_args()

    tokens_path     = Path(args.tokens)
    components_path = Path(args.components)
    livewire_path   = Path(args.livewire)
    output_path     = Path(args.output)

    # Leitura dos JSONs
    tokens     = json.loads(tokens_path.read_text()) if tokens_path.exists() else {}
    components = json.loads(components_path.read_text()) if components_path.exists() else []
    livewire   = json.loads(livewire_path.read_text()) if livewire_path.exists() else []

    # Gerar catálogo
    html = build_catalog(
        tokens=tokens,
        components=components,
        livewire=livewire,
        project_name=args.project,
        version=args.version,
    )

    # Salvar
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")
    print(f"✅ Catálogo gerado: {output_path}")
    print(f"   Componentes Blade: {len(components)}")
    print(f"   Componentes Livewire: {len(livewire)}")
    print(f"   Tokens: {len(tokens.get('colors', {}))}")


if __name__ == "__main__":
    main()
