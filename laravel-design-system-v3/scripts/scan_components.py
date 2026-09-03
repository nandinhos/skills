#!/usr/bin/env python3
"""
scan_components.py — Escaneia e cataloga componentes Blade do projeto Laravel
Laravel Design System Skill — Fase 1+2: Ingestão e Extração

Uso:
    python scan_components.py --views-dir /path/to/resources/views --output components.json
"""

import json
import re
import sys
import argparse
from pathlib import Path
from datetime import datetime


# Mapeamento de pasta → categoria
CATEGORY_BY_PATH = {
    "layout":     "layout",
    "layouts":    "layout",
    "forms":      "forms",
    "form":       "forms",
    "feedback":   "feedback",
    "alerts":     "feedback",
    "navigation": "navigation",
    "nav":        "navigation",
    "data":       "data",
    "tables":     "data",
    "actions":    "actions",
    "buttons":    "actions",
    "overlays":   "overlays",
    "modals":     "overlays",
    "media":      "media",
    "ui":         None,  # infer by name
}

# Mapeamento de nome → categoria (fallback)
CATEGORY_BY_NAME = [
    (r"(sidebar|navbar|nav|header|footer|shell|page|section|wrapper)", "layout"),
    (r"(input|select|textarea|checkbox|radio|switch|toggle|upload|form|field|label)", "forms"),
    (r"(alert|toast|badge|spinner|progress|skeleton|empty|notification)", "feedback"),
    (r"(breadcrumb|tabs?|pagination|dropdown|menu|step|wizard)", "navigation"),
    (r"(table|card|list|stat|grid|row|column|cell|data)", "data"),
    (r"(button|btn|link|action|copy)", "actions"),
    (r"(modal|drawer|dialog|tooltip|popover|overlay|confirm)", "overlays"),
    (r"(avatar|image|img|icon|logo|media|photo)", "media"),
]


def infer_category(file_path: Path) -> str:
    """Determina categoria do componente pelo caminho e nome."""
    parts = file_path.parts
    for part in parts:
        part_lower = part.lower()
        if part_lower in CATEGORY_BY_PATH:
            cat = CATEGORY_BY_PATH[part_lower]
            if cat:
                return cat

    # Fallback: inferir pelo nome do arquivo
    name = file_path.stem.lower()
    for pattern, category in CATEGORY_BY_NAME:
        if re.search(pattern, name):
            return category

    return "misc"


def extract_props(content: str) -> list:
    """Extrai props declarados via @props()."""
    props = []

    # Encontrar bloco @props([...])
    props_match = re.search(r"@props\(\s*\[(.+?)\]\s*\)", content, re.DOTALL)
    if not props_match:
        return props

    block = props_match.group(1)

    # Padrão: 'prop' => default_value
    # Suporta: null, false, true, 'string', [], 0, []
    prop_pattern = re.compile(
        r"['\"](\w+)['\"]"            # nome do prop
        r"\s*=>\s*"                    # =>
        r"(null|false|true|'[^']*'|\"[^\"]*\"|\[\]|\d+|[A-Z_]+)"  # valor default
    )

    # Também props sem default (só nome)
    required_pattern = re.compile(r"['\"](\w+)['\"](?!\s*=>)")

    found_with_defaults = set()
    for match in prop_pattern.finditer(block):
        name = match.group(1)
        default_raw = match.group(2).strip()

        # Inferir tipo pelo default
        type_map = {
            "null": "string|null",
            "false": "boolean",
            "true": "boolean",
            "[]": "array",
            "0": "integer",
        }
        prop_type = type_map.get(default_raw, "string" if default_raw.startswith("'") else "mixed")

        # Converter default para Python
        if default_raw == "null":
            default = None
        elif default_raw == "false":
            default = False
        elif default_raw == "true":
            default = True
        elif default_raw == "[]":
            default = []
        elif default_raw.isdigit():
            default = int(default_raw)
        else:
            default = default_raw.strip("'\"")

        props.append({
            "name":        name,
            "type":        prop_type,
            "required":    False,
            "default":     default,
            "description": ""
        })
        found_with_defaults.add(name)

    # Props sem default = required
    for match in required_pattern.finditer(block):
        name = match.group(1)
        if name not in found_with_defaults:
            props.append({
                "name":        name,
                "type":        "mixed",
                "required":    True,
                "default":     None,
                "description": ""
            })

    return props


def extract_slots(content: str) -> list:
    """Detecta slots nomeados e slot padrão no componente."""
    slots = []

    # Slot padrão: {{ $slot }}
    if re.search(r"\{\{\s*\$slot\s*\}\}", content):
        slots.append("default")

    # Slots nomeados: {{ $header }}, @isset($footer), $attributes->has('footer')
    named_slot_patterns = [
        r"\{\{\s*\$(\w+)\s*\}\}",
        r"@isset\(\s*\$(\w+)\s*\)",
        r"\$attributes->has\(['\"](\w+)['\"]\)",
    ]
    found = set()
    for pattern in named_slot_patterns:
        for match in re.finditer(pattern, content):
            name = match.group(1)
            if name not in ("slot", "attributes", "errors") and name not in found:
                slots.append(name)
                found.add(name)

    return slots


def extract_variants(content: str) -> list:
    """Detecta variantes disponíveis no componente."""
    variants = []

    # match($variant) patterns
    match_pattern = re.compile(r"match\s*\(\s*\$\w+\s*\)\s*\{([^}]+)\}", re.DOTALL)
    for match in match_pattern.finditer(content):
        block = match.group(1)
        variant_names = re.findall(r"['\"](\w+)['\"](?=\s*=>)", block)
        variants.extend(variant_names)

    # @if($variant === 'name') patterns
    if_pattern = re.compile(r"===\s*['\"](\w+)['\"]")
    for match in if_pattern.finditer(content):
        name = match.group(1)
        if name not in variants:
            variants.append(name)

    return list(dict.fromkeys(variants))  # dedup preserving order


def extract_dependencies(content: str, all_component_names: list) -> list:
    """Detecta componentes usados dentro deste componente."""
    deps = []
    # <x-forms.input>, <x-actions.button>, etc.
    usage_pattern = re.compile(r"<x-([\w./-]+)")
    for match in usage_pattern.finditer(content):
        component_ref = match.group(1).replace("/", ".")
        if component_ref not in deps:
            deps.append(component_ref)
    return deps


def extract_tailwind_classes(content: str) -> list:
    """Extrai classes Tailwind usadas no componente (para análise de tokens)."""
    # Todas as strings de classes
    class_strings = re.findall(r'class=["\']([^"\']+)["\']', content)
    class_strings += re.findall(r"@class\(\[([^\]]+)\]\)", content)

    classes = set()
    for cs in class_strings:
        for cls in cs.split():
            if cls and not cls.startswith("{") and not cls.startswith("{{"):
                classes.add(cls.strip("'\",:"))

    return sorted(list(classes))


def extract_example(content: str, component_name: str, category: str) -> str:
    """Gera exemplo de uso básico do componente."""
    props = extract_props(content)
    required_props = [p for p in props if p["required"]]

    tag = f"x-{category}.{component_name}" if category != "misc" else f"x-{component_name}"
    attrs = " ".join([f':{p["name"]}="..."' for p in required_props[:3]])

    return f"<{tag} {attrs} />" if attrs else f"<{tag} />"


def scan_blade_file(file_path: Path, views_root: Path, all_names: list) -> dict:
    """Analisa um único arquivo .blade.php e retorna seu catálogo."""
    content = file_path.read_text(encoding="utf-8", errors="ignore")

    # Caminho relativo ao views root
    relative = file_path.relative_to(views_root)
    category = infer_category(relative)
    name = file_path.stem.replace(".blade", "")  # remover .blade se present

    return {
        "name":              name,
        "category":          category,
        "type":              "blade",
        "file":              str(relative),
        "props":             extract_props(content),
        "slots":             extract_slots(content),
        "variants":          extract_variants(content),
        "dependencies":      extract_dependencies(content, all_names),
        "tailwind_classes":  extract_tailwind_classes(content),
        "wire_model_compatible": "wire:model" in content or "@props" in content,
        "alpine_data":       bool(re.search(r"x-data=", content)),
        "example_blade":     extract_example(content, name, category),
    }


def main():
    parser = argparse.ArgumentParser(description="Escanear componentes Blade de projeto Laravel")
    parser.add_argument("--views-dir", required=True, help="Caminho para resources/views")
    parser.add_argument("--output",    default="components.json", help="Arquivo de saída")
    parser.add_argument("--category",  default=None, help="Filtrar por categoria específica")
    args = parser.parse_args()

    views_root = Path(args.views_dir)
    if not views_root.exists():
        print(f"❌ Diretório não encontrado: {views_root}")
        sys.exit(1)

    # Encontrar todos os arquivos de componentes
    components_dir = views_root / "components"
    if not components_dir.exists():
        # Tentar views root diretamente
        components_dir = views_root

    blade_files = list(components_dir.rglob("*.blade.php"))
    all_names = [f.stem.replace(".blade", "") for f in blade_files]

    print(f"🔍 Escaneando: {components_dir}")
    print(f"  📄 {len(blade_files)} arquivos Blade encontrados\n")

    components = []
    categories = {}

    for blade_file in sorted(blade_files):
        try:
            component = scan_blade_file(blade_file, views_root, all_names)

            if args.category and component["category"] != args.category:
                continue

            components.append(component)
            cat = component["category"]
            categories[cat] = categories.get(cat, 0) + 1

            print(f"  ✅ [{cat:12}] {component['name']}")
            if component["props"]:
                required = [p["name"] for p in component["props"] if p["required"]]
                optional = [p["name"] for p in component["props"] if not p["required"]]
                if required:
                    print(f"              required: {', '.join(required)}")
                if optional:
                    print(f"              optional: {', '.join(optional[:5])}{'...' if len(optional) > 5 else ''}")

        except Exception as e:
            print(f"  ❌ Erro em {blade_file.name}: {e}")

    # Montar output
    output = {
        "$schema": "laravel-design-system/v1/components",
        "meta": {
            "total_components": len(components),
            "categories": categories,
            "generated_at": datetime.now().isoformat(),
            "source_dir": str(views_root),
        },
        "components": components
    }

    # Salvar
    output_path = Path(args.output)
    output_path.write_text(json.dumps(output, indent=2, ensure_ascii=False))

    print(f"\n📊 Resumo:")
    for cat, count in sorted(categories.items()):
        print(f"  {cat:12}: {count} componente(s)")
    print(f"\n📁 Salvo em: {output_path}")


if __name__ == "__main__":
    main()
