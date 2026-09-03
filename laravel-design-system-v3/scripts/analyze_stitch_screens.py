#!/usr/bin/env python3
"""
analyze_stitch_screens.py — Analisa o código HTML/CSS retornado pelo MCP Stitch
e extrai tokens de design + padrões de componentes

Uso:
    python3 analyze_stitch_screens.py \
        --screens-dir /tmp/ds-work-xxx/screens \
        --output      /tmp/ds-work-xxx/extracted.json
"""

import json
import re
import argparse
from pathlib import Path
from datetime import datetime
from collections import Counter, defaultdict


# ─── Paletas de cores canônicas para reconhecimento ───────────────────────────

SEMANTIC_KEYWORDS = {
    "primary":   ["primary", "brand", "main", "accent", "blue", "indigo"],
    "secondary": ["secondary", "second", "violet", "purple"],
    "neutral":   ["neutral", "gray", "grey", "slate", "zinc"],
    "success":   ["success", "green", "emerald", "positive"],
    "warning":   ["warning", "yellow", "amber", "orange", "caution"],
    "error":     ["error", "danger", "red", "rose", "negative", "destructive"],
    "info":      ["info", "cyan", "sky", "light-blue"],
}

# Componentes inferidos a partir de padrões HTML/CSS
COMPONENT_PATTERNS = [
    # (pattern, component_name, category)
    (r'type=["\'](?:text|email|password|search|tel|url)["\']', "input",       "forms"),
    (r'<select',                                                "select",      "forms"),
    (r'<textarea',                                              "textarea",    "forms"),
    (r'type=["\']checkbox["\']',                                "checkbox",    "forms"),
    (r'type=["\']radio["\']',                                   "radio",       "forms"),
    (r'<button',                                                "button",      "actions"),
    (r'role=["\']dialog["\']|class=["\'][^"\']*modal',          "modal",       "overlays"),
    (r'role=["\']alert["\']|class=["\'][^"\']*alert',           "alert",       "feedback"),
    (r'<table',                                                 "table",       "data"),
    (r'<nav|role=["\']navigation["\']',                         "navbar",      "layout"),
    (r'class=["\'][^"\']*sidebar',                              "sidebar",     "layout"),
    (r'class=["\'][^"\']*card',                                 "card",        "data"),
    (r'class=["\'][^"\']*badge',                                "badge",       "feedback"),
    (r'class=["\'][^"\']*avatar',                               "avatar",      "media"),
    (r'class=["\'][^"\']*toast|class=["\'][^"\']*notification', "toast",       "feedback"),
    (r'class=["\'][^"\']*breadcrumb',                           "breadcrumb",  "navigation"),
    (r'class=["\'][^"\']*pagination',                           "pagination",  "navigation"),
    (r'class=["\'][^"\']*tab',                                  "tabs",        "navigation"),
    (r'class=["\'][^"\']*dropdown',                             "dropdown",    "navigation"),
    (r'class=["\'][^"\']*tooltip',                              "tooltip",     "overlays"),
    (r'class=["\'][^"\']*spinner|class=["\'][^"\']*loading',    "spinner",     "feedback"),
    (r'class=["\'][^"\']*progress',                             "progress",    "feedback"),
    (r'class=["\'][^"\']*stat|class=["\'][^"\']*metric',        "stat-card",   "data"),
    (r'class=["\'][^"\']*empty-state|class=["\'][^"\']*empty',  "empty-state", "feedback"),
    (r'<footer',                                                "footer",      "layout"),
    (r'class=["\'][^"\']*drawer|class=["\'][^"\']*sheet',       "drawer",      "overlays"),
]

# Padrões Alpine.js / interações
INTERACTION_PATTERNS = [
    (r'x-data=',              "Alpine.js state management"),
    (r'x-show=',              "Conditional visibility"),
    (r'x-transition',         "CSS transitions via Alpine"),
    (r'@click',               "Click event handling"),
    (r'x-model=',             "Two-way data binding"),
    (r'@keydown',             "Keyboard navigation"),
    (r'x-cloak',              "Anti-flash pattern"),
    (r'wire:model',           "Livewire reactive binding"),
    (r'wire:click',           "Livewire action binding"),
    (r'wire:loading',         "Livewire loading state"),
    (r'wire:confirm',         "Livewire confirmation dialog"),
    (r'\.debounce\.',         "Input debounce"),
    (r'\.live\.',             "Live updates"),
    (r'@scroll\.window',      "Scroll detection"),
    (r'@click\.outside',      "Click outside detection"),
]


# ─── Extratores de tokens do CSS ──────────────────────────────────────────────

def extract_colors_from_css(css_content: str) -> dict:
    """Extrai todas as cores do CSS (hex, rgb, hsl, variáveis CSS)."""
    colors_found = defaultdict(set)

    # Hex colors: #fff, #ffffff, #ffffffff
    hex_pattern = re.compile(r'#([0-9a-fA-F]{3,8})\b')
    # RGB/RGBA
    rgb_pattern = re.compile(r'rgba?\([\d\s,./]+\)')
    # HSL/HSLA
    hsl_pattern = re.compile(r'hsla?\([\d\s%,./]+\)')
    # CSS variables com valores de cor
    var_color_pattern = re.compile(r'--([\w-]+)\s*:\s*(#[0-9a-fA-F]{3,8}|rgba?\([^)]+\)|hsla?\([^)]+\))')

    # Variáveis CSS nomeadas → mais confiáveis
    for match in var_color_pattern.finditer(css_content):
        var_name = match.group(1)
        value = match.group(2).strip()
        # Tentar categorizar pelo nome da variável
        for semantic, keywords in SEMANTIC_KEYWORDS.items():
            if any(kw in var_name.lower() for kw in keywords):
                colors_found[semantic].add(value)
                break
        else:
            colors_found["_named"].add(f"{var_name}:{value}")

    # Cores brutas (hex) — frequência de uso
    hex_counter = Counter()
    for match in hex_pattern.finditer(css_content):
        raw = match.group(0)
        # Normalizar para 6 dígitos
        hex_val = raw.lstrip('#')
        if len(hex_val) == 3:
            hex_val = ''.join(c*2 for c in hex_val)
        if len(hex_val) in (6, 8):
            hex_counter[f"#{hex_val.lower()}"] += 1

    # Top cores mais usadas → provavelmente fazem parte da paleta
    top_colors = [color for color, _ in hex_counter.most_common(20)]
    colors_found["_raw_palette"] = set(top_colors)

    return {k: list(v) for k, v in colors_found.items()}


def extract_typography_from_css(css_content: str) -> dict:
    """Extrai tokens tipográficos do CSS."""
    typography = {"fonts": set(), "sizes": set(), "weights": set(), "line_heights": set()}

    # font-family
    ff_pattern = re.compile(r'font-family\s*:\s*([^;{]+);')
    for match in ff_pattern.finditer(css_content):
        fonts_raw = match.group(1).strip()
        # Pegar apenas o primeiro font name (principal)
        first = fonts_raw.split(',')[0].strip().strip('"\'')
        if first and first.lower() not in ('inherit', 'initial', 'unset', 'var('):
            typography["fonts"].add(first)

    # font-size
    fs_pattern = re.compile(r'font-size\s*:\s*([\d.]+(?:px|rem|em|%|vw))')
    for match in fs_pattern.finditer(css_content):
        typography["sizes"].add(match.group(1))

    # font-weight
    fw_pattern = re.compile(r'font-weight\s*:\s*(\d{3})')
    for match in fw_pattern.finditer(css_content):
        typography["weights"].add(int(match.group(1)))

    # line-height
    lh_pattern = re.compile(r'line-height\s*:\s*([\d.]+(?:px|rem|em)?)')
    for match in lh_pattern.finditer(css_content):
        typography["line_heights"].add(match.group(1))

    return {k: sorted(list(v)) for k, v in typography.items()}


def extract_spacing_from_css(css_content: str) -> dict:
    """Extrai valores de espaçamento mais usados."""
    spacing_counter = Counter()

    spacing_pattern = re.compile(
        r'(?:margin|padding|gap|space)(?:-(?:top|right|bottom|left|x|y))?\s*:'
        r'\s*([\d.]+(?:px|rem|em))'
    )
    for match in spacing_pattern.finditer(css_content):
        spacing_counter[match.group(1)] += 1

    # Retornar os mais frequentes (provavelmente fazem parte da escala)
    common_spacing = [v for v, _ in spacing_counter.most_common(15)]
    return {"scale": sorted(common_spacing, key=lambda x: float(re.search(r'[\d.]+', x).group()))}


def extract_border_radius_from_css(css_content: str) -> list:
    """Extrai valores de border-radius usados."""
    counter = Counter()
    pattern = re.compile(r'border-radius\s*:\s*([\d.]+(?:px|rem|%|em))')
    for match in pattern.finditer(css_content):
        counter[match.group(1)] += 1
    return [v for v, _ in counter.most_common(8)]


def extract_shadows_from_css(css_content: str) -> list:
    """Extrai box-shadow values."""
    shadows = []
    pattern = re.compile(r'box-shadow\s*:\s*([^;}]+)')
    for match in pattern.finditer(css_content):
        shadow = match.group(1).strip()
        if shadow not in shadows and len(shadow) < 150:
            shadows.append(shadow)
    return shadows[:6]


# ─── Detector de componentes e interações ─────────────────────────────────────

def detect_components(html_content: str) -> dict:
    """Detecta componentes presentes no HTML de uma tela."""
    found = {}  # {category: [component_names]}

    for pattern, name, category in COMPONENT_PATTERNS:
        if re.search(pattern, html_content, re.IGNORECASE):
            if category not in found:
                found[category] = []
            if name not in found[category]:
                found[category].append(name)

    return found


def detect_interactions(html_content: str) -> list:
    """Detecta padrões de interação Alpine/Livewire no HTML."""
    found = []
    for pattern, description in INTERACTION_PATTERNS:
        if re.search(pattern, html_content, re.IGNORECASE):
            if description not in found:
                found.append(description)
    return found


def extract_tailwind_classes(html_content: str) -> dict:
    """Extrai classes Tailwind usadas — inferir tokens."""
    classes = Counter()

    class_pattern = re.compile(r'class=["\']([^"\']+)["\']')
    for match in class_pattern.finditer(html_content):
        for cls in match.group(1).split():
            cls = cls.strip()
            if cls:
                classes[cls] += 1

    # Classificar por tipo de token
    color_classes = {}
    spacing_classes = {}
    text_classes = []

    color_prefixes = ('bg-', 'text-', 'border-', 'ring-', 'from-', 'to-', 'via-', 'fill-', 'stroke-')
    spacing_prefixes = ('p-', 'px-', 'py-', 'pt-', 'pb-', 'pl-', 'pr-', 'm-', 'mx-', 'my-', 'mt-', 'mb-', 'ml-', 'mr-', 'gap-', 'space-')
    text_prefixes = ('text-', 'font-', 'tracking-', 'leading-')

    # Valid Tailwind color palette names (not utilities)
    VALID_PALETTES = {
        'primary','secondary','neutral','gray','slate','zinc','stone','red','orange',
        'amber','yellow','lime','green','emerald','teal','cyan','sky','blue','indigo',
        'violet','purple','fuchsia','pink','rose','success','warning','error','info',
        'brand','accent','muted','foreground','background','surface','dark','light',
    }

    for cls, count in classes.most_common():
        # Cor: bg-primary-500, text-neutral-700, etc.
        color_match = re.match(r"(bg|text|border|ring|from|to|via)-([\w]+)(?:-(\d+))?$", cls)
        if color_match:
            prefix, palette, shade = color_match.groups()
            # Only keep actual color palette names
            if palette.lower() not in VALID_PALETTES:
                continue
            key = palette
            if key not in color_classes:
                color_classes[key] = []
            if shade and shade not in color_classes[key]:
                color_classes[key].append(shade)

        # Tamanhos texto
        text_size = re.match(r'text-(xs|sm|base|lg|xl|2xl|3xl|4xl|5xl|6xl)', cls)
        if text_size and text_size.group(1) not in text_classes:
            text_classes.append(text_size.group(1))

    return {
        "color_palette_usage": color_classes,
        "text_sizes_used":     text_classes,
        "top_classes":         dict(classes.most_common(30)),
    }


# ─── Processador de telas ─────────────────────────────────────────────────────

def process_screen(screen_dir: Path) -> dict:
    """Processa uma pasta de tela (HTML + CSS retornados pelo Stitch)."""
    result = {
        "name":         screen_dir.name,
        "components":   {},
        "interactions": [],
        "tokens":       {},
    }

    # Ler HTML
    html_content = ""
    for ext in ("*.html", "*.blade.php", "index.html"):
        files = list(screen_dir.glob(ext))
        if files:
            html_content = files[0].read_text(encoding="utf-8", errors="ignore")
            break

    # Ler CSS
    css_content = ""
    for ext in ("*.css", "styles.css", "style.css"):
        files = list(screen_dir.glob(ext))
        if files:
            css_content = files[0].read_text(encoding="utf-8", errors="ignore")
            break

    # CSS inline no HTML
    inline_css = re.findall(r'<style[^>]*>(.*?)</style>', html_content, re.DOTALL)
    css_content += "\n".join(inline_css)

    if html_content:
        result["components"]   = detect_components(html_content)
        result["interactions"] = detect_interactions(html_content)
        result["tailwind"]     = extract_tailwind_classes(html_content)

    if css_content:
        result["tokens"] = {
            "colors":        extract_colors_from_css(css_content),
            "typography":    extract_typography_from_css(css_content),
            "spacing":       extract_spacing_from_css(css_content),
            "borderRadius":  extract_border_radius_from_css(css_content),
            "shadows":       extract_shadows_from_css(css_content),
        }

    return result


def merge_screens(screens: list) -> dict:
    """Consolida dados de todas as telas em um único design system."""
    merged = {
        "components":   defaultdict(set),
        "interactions": set(),
        "tokens": {
            "colors":       defaultdict(set),
            "fonts":        set(),
            "font_sizes":   set(),
            "font_weights": set(),
            "spacing":      set(),
            "border_radius": set(),
            "shadows":      set(),
        },
        "tailwind": {
            "color_palette_usage": defaultdict(set),
            "text_sizes_used": set(),
        }
    }

    for screen in screens:
        # Componentes
        for cat, comps in screen.get("components", {}).items():
            merged["components"][cat].update(comps)

        # Interações
        merged["interactions"].update(screen.get("interactions", []))

        # Tokens de CSS
        tokens = screen.get("tokens", {})
        for semantic, values in tokens.get("colors", {}).items():
            merged["tokens"]["colors"][semantic].update(values)
        merged["tokens"]["fonts"].update(tokens.get("typography", {}).get("fonts", []))
        merged["tokens"]["font_sizes"].update(tokens.get("typography", {}).get("sizes", []))
        merged["tokens"]["font_weights"].update(tokens.get("typography", {}).get("weights", []))
        merged["tokens"]["spacing"].update(tokens.get("spacing", {}).get("scale", []))
        merged["tokens"]["border_radius"].update(tokens.get("borderRadius", []))
        merged["tokens"]["shadows"].update(tokens.get("shadows", []))

        # Tailwind
        tw = screen.get("tailwind", {})
        for palette, shades in tw.get("color_palette_usage", {}).items():
            merged["tailwind"]["color_palette_usage"][palette].update(shades)
        merged["tailwind"]["text_sizes_used"].update(tw.get("text_sizes_used", []))

    # Serializar sets para listas
    return {
        "components": {cat: sorted(list(comps)) for cat, comps in merged["components"].items()},
        "interactions": sorted(list(merged["interactions"])),
        "tokens": {
            "colors": {k: sorted(list(v)) for k, v in merged["tokens"]["colors"].items()},
            "fonts": sorted(list(merged["tokens"]["fonts"])),
            "font_sizes": sorted(list(merged["tokens"]["font_sizes"])),
            "font_weights": sorted(list(merged["tokens"]["font_weights"])),
            "spacing": sorted(list(merged["tokens"]["spacing"])),
            "border_radius": sorted(list(merged["tokens"]["border_radius"])),
            "shadows": list(merged["tokens"]["shadows"])[:6],
        },
        "tailwind": {
            "color_palette_usage": {k: sorted(list(v)) for k, v in merged["tailwind"]["color_palette_usage"].items()},
            "text_sizes_used": sorted(list(merged["tailwind"]["text_sizes_used"])),
        }
    }


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--screens-dir", required=True)
    parser.add_argument("--output",      required=True)
    parser.add_argument("--project-id",  default="")
    parser.add_argument("--project-title", default="Design System")
    args = parser.parse_args()

    screens_dir = Path(args.screens_dir)
    screen_dirs = [d for d in screens_dir.iterdir() if d.is_dir()]

    if not screen_dirs:
        # Se não tem subpastas, tratar o próprio dir como uma tela
        screen_dirs = [screens_dir]

    screens_data = []
    for screen_dir in sorted(screen_dirs):
        data = process_screen(screen_dir)
        screens_data.append(data)

    # Consolidar
    merged = merge_screens(screens_data)

    output = {
        "$schema": "laravel-design-system/v1/extracted",
        "meta": {
            "project_title": args.project_title,
            "project_id":    args.project_id,
            "screens_count": len(screen_dirs),
            "screens":       [s["name"] for s in screens_data],
            "generated_at":  datetime.now().isoformat(),
        },
        "summary": {
            "total_components":  sum(len(v) for v in merged["components"].values()),
            "total_interactions": len(merged["interactions"]),
            "color_palettes":    len([k for k in merged["tokens"]["colors"] if not k.startswith("_")]),
            "font_families":     len(merged["tokens"]["fonts"]),
        },
        "design_data": merged,
        "per_screen":  screens_data,
    }

    Path(args.output).write_text(json.dumps(output, indent=2, ensure_ascii=False))

    print(f"✅ {len(screen_dirs)} telas analisadas")
    comps = sum(len(v) for v in merged["components"].values())
    print(f"   {comps} padrões de componente")
    print(f"   {len(merged['interactions'])} padrões de interação")
    print(f"   {len(merged['tokens']['fonts'])} famílias tipográficas")


if __name__ == "__main__":
    main()
