#!/usr/bin/env python3
"""
scan_livewire.py — Escaneia e cataloga componentes Livewire 4 do projeto Laravel
Laravel Design System Skill — Fase 1+2: Ingestão e Extração

Uso:
    python scan_livewire.py --livewire-dir /path/to/app/Livewire --output livewire.json
"""

import json
import re
import sys
import argparse
from pathlib import Path
from datetime import datetime


# Traits Livewire conhecidos e o que indicam
KNOWN_TRAITS = {
    "WithPagination":         "paginação automática",
    "WithFileUploads":        "upload de arquivos",
    "WithSorting":            "ordenação de colunas",
    "WithBulkActions":        "ações em lote",
    "WithFiltering":          "filtros avançados",
    "WithQueryString":        "estado na URL (query string)",
    "InteractsWithSession":   "acesso à sessão",
    "HasStreamedResponse":    "streaming de resposta",
}

# Atributos PHP 8 do Livewire 4
LIVEWIRE_ATTRIBUTES = [
    "Computed",
    "On",
    "Locked",
    "Modelable",
    "Validate",
    "Url",
    "Session",
    "Cookie",
    "Reactive",
    "Renderless",
    "Layout",
    "Title",
    "Isolate",
    "Lazy",
]


def extract_class_name(content: str) -> str | None:
    """Extrai nome da classe PHP."""
    match = re.search(r"class\s+(\w+)\s+extends\s+Component", content)
    return match.group(1) if match else None


def extract_namespace(content: str) -> str:
    """Extrai namespace da classe."""
    match = re.search(r"^namespace\s+([\w\\]+);", content, re.MULTILINE)
    return match.group(1) if match else "App\\Livewire"


def extract_traits(content: str) -> list:
    """Extrai traits usados no componente."""
    traits = []
    # use TraitA, TraitB;
    use_pattern = re.compile(r"^\s+use\s+([\w,\s\\]+);", re.MULTILINE)
    for match in use_pattern.finditer(content):
        trait_list = match.group(1)
        for trait in re.split(r"[,\s]+", trait_list):
            trait = trait.strip()
            if trait and not trait.startswith("\\"):
                short_name = trait.split("\\")[-1]
                if short_name in KNOWN_TRAITS:
                    traits.append({
                        "trait":       short_name,
                        "capability":  KNOWN_TRAITS[short_name]
                    })
                elif short_name:
                    traits.append({"trait": short_name, "capability": "custom"})
    return traits


def extract_public_properties(content: str) -> list:
    """Extrai propriedades públicas (wire:model-able e props)."""
    properties = []

    # Padrão: public TypeHint $name = default;
    prop_pattern = re.compile(
        r"(?:public\s+)((?:readonly\s+)?(?:\??\w+(?:\|\w+)?\s+)?)\$(\w+)"
        r"(?:\s*=\s*([^;]+))?;",
        re.MULTILINE
    )

    # Detectar atributos acima da propriedade
    for match in prop_pattern.finditer(content):
        type_hint = match.group(1).strip()
        name = match.group(2)
        default_raw = match.group(3)

        # Pular propriedades internas do Livewire
        if name in ("listeners", "queryString", "rules", "messages"):
            continue

        # Verificar se tem #[Locked] acima
        preceding = content[max(0, match.start()-200):match.start()]
        is_locked = "#[Locked]" in preceding or "Locked" in preceding

        # Verificar se tem #[Modelable]
        is_modelable = "#[Modelable]" in preceding or "Modelable" in preceding

        # Verificar se tem #[Url]
        has_url = "#[Url]" in preceding or "Url" in preceding

        # Inferir tipo
        prop_type = "mixed"
        if type_hint:
            clean_type = type_hint.replace("readonly", "").replace("?", "").strip()
            if clean_type:
                prop_type = clean_type

        # Default value
        default = None
        if default_raw:
            default_raw = default_raw.strip()
            if default_raw in ("null", "NULL"):
                default = None
            elif default_raw in ("false", "FALSE"):
                default = False
            elif default_raw in ("true", "TRUE"):
                default = True
            elif default_raw.startswith("["):
                default = []
            elif default_raw.isdigit():
                default = int(default_raw)
            elif default_raw.startswith("'") or default_raw.startswith('"'):
                default = default_raw.strip("'\"")
            else:
                default = default_raw

        properties.append({
            "name":       name,
            "type":       prop_type,
            "default":    default,
            "locked":     is_locked,
            "modelable":  is_modelable,
            "in_url":     has_url,
            "readonly":   "readonly" in (type_hint or ""),
        })

    return properties


def extract_computed_properties(content: str) -> list:
    """Extrai computeds marcados com #[Computed]."""
    computeds = []
    computed_pattern = re.compile(
        r"#\[Computed[^\]]*\]\s*\n\s*public\s+function\s+(\w+)\s*\([^)]*\)\s*(?::\s*([\w|?]+))?",
        re.MULTILINE
    )
    for match in computed_pattern.finditer(content):
        computeds.append({
            "name":        match.group(1),
            "return_type": match.group(2) or "mixed",
        })
    return computeds


def extract_events_emitted(content: str) -> list:
    """Extrai eventos emitidos via $this->dispatch()."""
    events = []
    dispatch_pattern = re.compile(
        r"\$this->dispatch\(\s*['\"]([^'\"]+)['\"]"
    )
    for match in dispatch_pattern.finditer(content):
        event = match.group(1)
        if event not in events:
            events.append(event)
    return events


def extract_events_listened(content: str) -> list:
    """Extrai eventos escutados via #[On()] ou $listeners."""
    events = []

    # #[On('event-name')]
    on_pattern = re.compile(r"#\[On\s*\(\s*['\"]([^'\"]+)['\"]")
    for match in on_pattern.finditer(content):
        event = match.group(1)
        if event not in events:
            events.append(event)

    # protected $listeners = ['event' => 'method']
    listeners_pattern = re.compile(
        r"protected\s+\$listeners\s*=\s*\[([^\]]+)\]", re.DOTALL
    )
    listeners_match = listeners_pattern.search(content)
    if listeners_match:
        block = listeners_match.group(1)
        for item_match in re.finditer(r"['\"]([^'\"]+)['\"]", block):
            event = item_match.group(1)
            if event not in events:
                events.append(event)

    return events


def extract_validation_rules(content: str) -> dict:
    """Extrai regras de validação definidas no componente."""
    rules = {}

    # #[Validate('required|email')]
    validate_pattern = re.compile(
        r"#\[Validate\s*\(\s*['\"]([^'\"]+)['\"](?:\s*,\s*as:\s*['\"]([^'\"]+)['\"])?\s*\)\s*\]\s*\n\s*public\s+\S+\s+\$(\w+)"
    )
    for match in validate_pattern.finditer(content):
        rules[match.group(3)] = {
            "rule": match.group(1),
            "as": match.group(2) or match.group(3)
        }

    # protected $rules = ['field' => 'required']
    rules_prop_pattern = re.compile(
        r"protected\s+\$rules\s*=\s*\[([^\]]+)\]", re.DOTALL
    )
    rules_match = rules_prop_pattern.search(content)
    if rules_match:
        block = rules_match.group(1)
        for item in re.finditer(r"['\"](\w+)['\"].*?=>\s*['\"]([^'\"]+)['\"]", block):
            rules[item.group(1)] = {"rule": item.group(2)}

    return rules


def find_view_path(class_name: str, livewire_dir: Path) -> str:
    """Infere o caminho da view Blade correspondente."""
    # DataTable → data-table → livewire/data-table.blade.php
    kebab = re.sub(r'(?<!^)(?=[A-Z])', '-', class_name).lower()
    return f"resources/views/livewire/{kebab}.blade.php"


def scan_livewire_file(file_path: Path, livewire_root: Path) -> dict | None:
    """Analisa um único arquivo PHP de componente Livewire."""
    content = file_path.read_text(encoding="utf-8", errors="ignore")

    # Verificar se é realmente um componente Livewire
    if "extends Component" not in content and "Livewire\\Component" not in content:
        return None

    class_name = extract_class_name(content)
    if not class_name:
        return None

    namespace = extract_namespace(content)
    relative = file_path.relative_to(livewire_root)

    return {
        "name":                class_name,
        "namespace":           f"{namespace}\\{class_name}",
        "file":                str(relative),
        "view":                find_view_path(class_name, livewire_root),
        "type":                "livewire",
        "traits":              extract_traits(content),
        "public_properties":   extract_public_properties(content),
        "computed":            extract_computed_properties(content),
        "events_emitted":      extract_events_emitted(content),
        "events_listened":     extract_events_listened(content),
        "validation_rules":    extract_validation_rules(content),
        "example_livewire":    f"<livewire:{class_name.lower()} />",
        "example_blade":       f"@livewire('{class_name.lower()}')",
    }


def main():
    parser = argparse.ArgumentParser(description="Escanear componentes Livewire 4")
    parser.add_argument("--livewire-dir", required=True, help="Caminho para app/Livewire")
    parser.add_argument("--output",       default="livewire.json", help="Arquivo de saída")
    args = parser.parse_args()

    livewire_root = Path(args.livewire_dir)
    if not livewire_root.exists():
        print(f"❌ Diretório não encontrado: {livewire_root}")
        sys.exit(1)

    php_files = list(livewire_root.rglob("*.php"))
    print(f"🔍 Escaneando: {livewire_root}")
    print(f"  📄 {len(php_files)} arquivos PHP encontrados\n")

    components = []
    for php_file in sorted(php_files):
        try:
            component = scan_livewire_file(php_file, livewire_root)
            if not component:
                continue

            components.append(component)

            traits = [t["trait"] for t in component["traits"]]
            props_count = len(component["public_properties"])
            events_count = len(component["events_emitted"]) + len(component["events_listened"])

            print(f"  ✅ {component['name']}")
            if traits:
                print(f"     traits: {', '.join(traits)}")
            print(f"     props: {props_count}, events: {events_count}")
            if component["computed"]:
                computeds = [c["name"] for c in component["computed"]]
                print(f"     computed: {', '.join(computeds)}")

        except Exception as e:
            print(f"  ❌ Erro em {php_file.name}: {e}")

    output = {
        "$schema": "laravel-design-system/v1/livewire",
        "meta": {
            "total_components": len(components),
            "generated_at": datetime.now().isoformat(),
            "source_dir": str(livewire_root),
        },
        "components": components
    }

    output_path = Path(args.output)
    output_path.write_text(json.dumps(output, indent=2, ensure_ascii=False))

    print(f"\n📊 Total: {len(components)} componentes Livewire catalogados")
    print(f"📁 Salvo em: {output_path}")


if __name__ == "__main__":
    main()
