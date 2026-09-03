#!/usr/bin/env python3
"""
extract_tokens.py — Extrai design tokens do tailwind.config.js e CSS customizado
Laravel Design System Skill — Fase 1: Ingestão / Fase 2: Extração

Uso:
    python extract_tokens.py --project-root /path/to/project --output tokens.json
"""

import json
import re
import sys
import argparse
from pathlib import Path
from datetime import datetime


def parse_tailwind_config(config_path: Path) -> dict:
    """
    Lê o tailwind.config.js e extrai tokens via regex + heurística.
    Não executa JS — usa parsing seguro de texto.
    """
    if not config_path.exists():
        print(f"⚠️  tailwind.config.js não encontrado em {config_path}")
        return {}

    content = config_path.read_text()
    tokens = {}

    # Detectar versão do Tailwind (v3 vs v4)
    if "import tailwindcss" in content or "@import 'tailwindcss'" in content:
        tokens["_tailwind_version"] = "4.x"
    else:
        tokens["_tailwind_version"] = "3.x"

    # Extrair cores (theme.extend.colors ou theme.colors)
    colors = extract_color_tokens(content)
    if colors:
        tokens["colors"] = colors

    # Extrair fontFamily
    fonts = extract_font_tokens(content)
    if fonts:
        tokens["fontFamily"] = fonts

    # Extrair fontSize
    font_sizes = extract_font_size_tokens(content)
    if font_sizes:
        tokens["fontSize"] = font_sizes

    # Extrair borderRadius
    radii = extract_simple_tokens(content, "borderRadius")
    if radii:
        tokens["borderRadius"] = radii

    # Extrair boxShadow
    shadows = extract_shadow_tokens(content)
    if shadows:
        tokens["boxShadow"] = shadows

    # Extrair spacing customizado
    spacing = extract_simple_tokens(content, "spacing")
    if spacing:
        tokens["spacing"] = spacing

    # Extrair plugins utilizados
    plugins = extract_plugins(content)
    if plugins:
        tokens["plugins"] = plugins

    return tokens


def extract_color_tokens(content: str) -> dict:
    """Extrai tokens de cores com suporte a paletas aninhadas."""
    colors = {}

    # Padrão: 'primary': { '500': '#0ea5e9', ... }
    palette_pattern = re.compile(
        r"['\"](\w+)['\"]:\s*\{([^{}]+?)\}",
        re.DOTALL
    )

    # Padrão simples: 'primary': '#hexcolor'
    simple_pattern = re.compile(
        r"['\"](\w+)['\"]:\s*['\"]([#\w(),%.\s]+)['\"]"
    )

    # Encontrar bloco de colors no config
    colors_block_match = re.search(
        r"colors\s*:\s*\{(.+?)\}(?=\s*,?\s*\n\s*\w+\s*:|\s*\})",
        content, re.DOTALL
    )

    if not colors_block_match:
        # Tentar extend.colors
        colors_block_match = re.search(
            r"extend\s*:\s*\{.*?colors\s*:\s*\{(.+?)\}",
            content, re.DOTALL
        )

    if colors_block_match:
        block = colors_block_match.group(1)

        # Paletas com shades
        for match in palette_pattern.finditer(block):
            name, inner = match.group(1), match.group(2)
            shades = {}
            for shade_match in simple_pattern.finditer(inner):
                shade_key = shade_match.group(1)
                shade_val = shade_match.group(2).strip()
                if re.match(r'^#[0-9a-fA-F]{3,8}$', shade_val) or shade_val.startswith('rgb'):
                    shades[shade_key] = shade_val
            if shades:
                colors[name] = shades

        # Cores simples sem shades
        for match in simple_pattern.finditer(block):
            name = match.group(1)
            value = match.group(2).strip()
            if name not in colors and (re.match(r'^#[0-9a-fA-F]{3,8}$', value) or value.startswith('rgb')):
                colors[name] = value

    return colors


def extract_font_tokens(content: str) -> dict:
    """Extrai fontFamily tokens."""
    fonts = {}
    pattern = re.compile(
        r"fontFamily\s*:\s*\{(.+?)\}",
        re.DOTALL
    )
    match = pattern.search(content)
    if match:
        block = match.group(1)
        font_pattern = re.compile(r"['\"](\w+)['\"]:\s*\[([^\]]+)\]")
        for m in font_pattern.finditer(block):
            key = m.group(1)
            values = [v.strip().strip("'\"") for v in m.group(2).split(",")]
            fonts[key] = values
    return fonts


def extract_font_size_tokens(content: str) -> dict:
    """Extrai fontSize tokens."""
    sizes = {}
    pattern = re.compile(r"fontSize\s*:\s*\{(.+?)\}", re.DOTALL)
    match = pattern.search(content)
    if match:
        block = match.group(1)
        simple = re.compile(r"['\"](\w+)['\"]:\s*['\"]([^'\"]+)['\"]")
        for m in simple.finditer(block):
            sizes[m.group(1)] = m.group(2)
    return sizes


def extract_shadow_tokens(content: str) -> dict:
    """Extrai boxShadow tokens."""
    shadows = {}
    pattern = re.compile(r"boxShadow\s*:\s*\{(.+?)\}", re.DOTALL)
    match = pattern.search(content)
    if match:
        block = match.group(1)
        shadow_pattern = re.compile(r"['\"](\w+)['\"]:\s*['\"]([^'\"]+)['\"]")
        for m in shadow_pattern.finditer(block):
            shadows[m.group(1)] = m.group(2)
    return shadows


def extract_simple_tokens(content: str, token_name: str) -> dict:
    """Extrai tokens simples de chave-valor."""
    tokens = {}
    pattern = re.compile(rf"{token_name}\s*:\s*\{{(.+?)\}}", re.DOTALL)
    match = pattern.search(content)
    if match:
        block = match.group(1)
        item_pattern = re.compile(r"['\"]([^'\"]+)['\"]:\s*['\"]([^'\"]+)['\"]")
        for m in item_pattern.finditer(block):
            tokens[m.group(1)] = m.group(2)
    return tokens


def extract_plugins(content: str) -> list:
    """Extrai lista de plugins Tailwind usados."""
    plugins = []
    plugin_patterns = [
        r"require\(['\"](@tailwindcss/[^'\"]+)['\"]",
        r"require\(['\"](tailwind-[^'\"]+)['\"]",
    ]
    for pattern in plugin_patterns:
        for match in re.finditer(pattern, content):
            plugins.append(match.group(1))
    return list(set(plugins))


def parse_css_custom_properties(css_path: Path) -> dict:
    """
    Extrai CSS custom properties do app.css como fallback de tokens.
    Ex: --color-primary: #0ea5e9;
    """
    if not css_path.exists():
        return {}

    content = css_path.read_text()
    css_vars = {}

    # Extrair variáveis de :root ou @layer base
    var_pattern = re.compile(r"--([\w-]+)\s*:\s*([^;]+);")
    for match in var_pattern.finditer(content):
        name = match.group(1)
        value = match.group(2).strip()
        css_vars[name] = value

    # Organizar por categoria
    organized = {"colors": {}, "spacing": {}, "other": {}}
    for name, value in css_vars.items():
        if "color" in name or re.match(r'^#[0-9a-fA-F]', value):
            organized["colors"][name] = value
        elif "space" in name or "gap" in name or "padding" in name:
            organized["spacing"][name] = value
        else:
            organized["other"][name] = value

    return organized


def detect_semantic_colors(colors: dict) -> dict:
    """
    Detecta cores semânticas (success, error, warning, info)
    baseado em nomes comuns de paletas.
    """
    semantic_map = {
        "success": ["success", "green", "emerald", "lime"],
        "error":   ["error", "danger", "red", "rose"],
        "warning": ["warning", "warn", "yellow", "amber", "orange"],
        "info":    ["info", "blue", "sky", "cyan", "indigo"],
    }

    semantic = {}
    for semantic_name, keywords in semantic_map.items():
        for palette_name in colors.keys():
            if any(kw in palette_name.lower() for kw in keywords):
                palette = colors[palette_name]
                if isinstance(palette, dict):
                    semantic[semantic_name] = {
                        "light":   palette.get("100", palette.get("200", "")),
                        "default": palette.get("500", palette.get("600", "")),
                        "dark":    palette.get("700", palette.get("800", "")),
                    }
                break

    return semantic


def build_tokens_output(tailwind_tokens: dict, css_vars: dict, project_root: Path) -> dict:
    """Monta o objeto final de tokens."""
    colors = tailwind_tokens.get("colors", {})
    semantic = detect_semantic_colors(colors)

    return {
        "$schema": "laravel-design-system/v1/tokens",
        "meta": {
            "project": project_root.name,
            "generated_at": datetime.now().isoformat(),
            "source": "tailwind",
            "tailwind_version": tailwind_tokens.get("_tailwind_version", "3.x"),
        },
        "tokens": {
            "colors": {
                **{k: v for k, v in colors.items() if k != "_tailwind_version"},
                "semantic": semantic,
            },
            "typography": {
                "fonts":   tailwind_tokens.get("fontFamily", {}),
                "scale":   tailwind_tokens.get("fontSize", {}),
                "weights": tailwind_tokens.get("fontWeight", {}),
            },
            "spacing":      tailwind_tokens.get("spacing", {}),
            "borderRadius": tailwind_tokens.get("borderRadius", {}),
            "shadows":      tailwind_tokens.get("boxShadow", {}),
            "plugins":      tailwind_tokens.get("plugins", []),
            "css_vars":     css_vars,
        }
    }


def main():
    parser = argparse.ArgumentParser(description="Extrair design tokens de projeto Laravel")
    parser.add_argument("--project-root", required=True, help="Caminho raiz do projeto Laravel")
    parser.add_argument("--output", default="tokens.json", help="Arquivo de saída")
    args = parser.parse_args()

    project_root = Path(args.project_root)

    if not project_root.exists():
        print(f"❌ Diretório não encontrado: {project_root}")
        sys.exit(1)

    print(f"🔍 Analisando projeto: {project_root.name}")

    # 1. Tailwind config
    tailwind_config = project_root / "tailwind.config.js"
    print(f"  📄 tailwind.config.js... ", end="")
    tailwind_tokens = parse_tailwind_config(tailwind_config)
    print("✅" if tailwind_tokens else "⚠️  vazio")

    # 2. CSS customizado
    css_path = project_root / "resources" / "css" / "app.css"
    print(f"  📄 app.css... ", end="")
    css_vars = parse_css_custom_properties(css_path)
    print("✅" if css_vars else "⚠️  sem variáveis CSS custom")

    # 3. Montar output
    output = build_tokens_output(tailwind_tokens, css_vars, project_root)

    # 4. Salvar
    output_path = Path(args.output)
    output_path.write_text(json.dumps(output, indent=2, ensure_ascii=False))

    colors_count = len(output["tokens"]["colors"]) - 1  # sem "semantic"
    print(f"\n✅ Tokens extraídos:")
    print(f"  🎨 {colors_count} paletas de cores")
    print(f"  🔤 {len(output['tokens']['typography']['fonts'])} famílias tipográficas")
    print(f"  📦 {len(output['tokens']['plugins'])} plugins Tailwind")
    print(f"\n📁 Salvo em: {output_path}")


if __name__ == "__main__":
    main()
