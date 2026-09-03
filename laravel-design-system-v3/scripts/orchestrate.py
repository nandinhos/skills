#!/usr/bin/env python3
"""
orchestrate.py — Orquestrador principal do Laravel Design System Skill
Gerencia pasta temporária, executa pipeline completo, limpa ao final.

Este script é chamado internamente pela skill — o usuário nunca o executa diretamente.

Uso:
    # Via Stitch (bloco JSON parseado)
    python3 orchestrate.py \
        --mode stitch \
        --stitch-data '{"title":"Proj","id":"xxx","screens":[...]}' \
        --screens-base /tmp/ds-work-xxx/screens

    # Via projeto local
    python3 orchestrate.py \
        --mode local \
        --project-root /caminho/do/projeto \
        --project-name "MeuProjeto"
"""

import json
import sys
import shutil
import argparse
import subprocess
import tempfile
from pathlib import Path
from datetime import datetime


SKILL_DIR = Path(__file__).parent.parent


def run(cmd: list, cwd=None) -> tuple[int, str, str]:
    """Executa um comando e retorna (returncode, stdout, stderr)."""
    result = subprocess.run(
        cmd, cwd=cwd,
        capture_output=True, text=True
    )
    return result.returncode, result.stdout, result.stderr


def build_design_system_from_extracted(
    extracted_path: Path,
    project_title: str,
    output_dir: Path
) -> dict:
    """
    Constrói o design-system.json a partir dos dados extraídos (Stitch ou local).
    Consolida tokens, componentes e gera o artefato final.
    """
    extracted = json.loads(extracted_path.read_text())
    design_data = extracted.get("design_data", {})
    meta = extracted.get("meta", {})

    # ── Tokens de cor ──────────────────────────────────────────────────────────
    raw_colors = design_data.get("tokens", {}).get("colors", {})
    tw_palette = design_data.get("tailwind", {}).get("color_palette_usage", {})

    # Construir paleta Tailwind a partir do uso detectado
    color_tokens = {}
    for palette, shades in tw_palette.items():
        if shades:
            # Paleta com shades detectados
            color_tokens[palette] = {shade: f"/* {palette}-{shade} */" for shade in sorted(shades)}
        else:
            color_tokens[palette] = {}

    # Enriquecer com cores reais extraídas do CSS
    for semantic, values in raw_colors.items():
        if not semantic.startswith("_") and values:
            if semantic not in color_tokens:
                color_tokens[semantic] = {}
            # Tentar associar valores reais aos shades
            for i, val in enumerate(values[:10]):
                shade = ["50", "100", "200", "300", "400", "500", "600", "700", "800", "900"][i]
                color_tokens[semantic][shade] = val

    # ── Tipografia ─────────────────────────────────────────────────────────────
    fonts = design_data.get("tokens", {}).get("fonts", [])
    font_sizes = design_data.get("tokens", {}).get("font_sizes", [])
    font_weights = design_data.get("tokens", {}).get("font_weights", [])
    tw_text_sizes = design_data.get("tailwind", {}).get("text_sizes_used", [])

    typography = {
        "fonts": {
            "sans": fonts[:2] if fonts else ["Inter", "ui-sans-serif"],
            "mono": [f for f in fonts if any(kw in f.lower() for kw in ["mono", "code", "jet"])] or ["ui-monospace"],
        },
        "scale": {},
        "weights": sorted(list(set(font_weights or [400, 500, 600, 700]))),
    }

    # Escala de tamanhos — priorizar Tailwind, complementar com CSS
    for size_name in (tw_text_sizes or ["xs", "sm", "base", "lg", "xl", "2xl", "3xl"]):
        typography["scale"][size_name] = size_name

    # ── Componentes ───────────────────────────────────────────────────────────
    components_detected = design_data.get("components", {})
    component_catalog = []

    for category, names in components_detected.items():
        for name in names:
            needs_livewire = name in [
                "modal", "drawer", "data-table", "toast", "tabs",
                "sidebar", "pagination", "confirm-dialog"
            ]
            component_catalog.append({
                "name":               name,
                "category":           category,
                "type":               "blade+livewire" if needs_livewire else "blade",
                "blade_tag":          f"x-{category}.{name}",
                "livewire_component": needs_livewire,
                "file":               f"resources/views/components/{category}/{name}.blade.php",
                "variants":           infer_variants(name),
                "wire_model_compatible": name in ["input", "select", "textarea", "checkbox", "radio", "switch"],
            })

    # ── Padrões de interação ───────────────────────────────────────────────────
    interactions = design_data.get("interactions", [])

    # ── Tokens extras ─────────────────────────────────────────────────────────
    border_radius = design_data.get("tokens", {}).get("border_radius", [])
    shadows = design_data.get("tokens", {}).get("shadows", [])
    spacing = design_data.get("tokens", {}).get("spacing", [])

    # ── Montar manifesto final ────────────────────────────────────────────────
    manifest = {
        "$schema": "laravel-design-system/v1/manifest",
        "meta": {
            "name":           project_title,
            "version":        "1.0.0",
            "description":    f"Design system extraído de {meta.get('screens_count', 0)} telas Stitch",
            "generated_at":   datetime.now().isoformat(),
            "source":         "stitch" if meta.get("project_id") else "local",
            "source_project": meta.get("project_title", project_title),
            "screens":        meta.get("screens", []),
            "stack": {
                "laravel":  "12.x",
                "livewire": "4.x",
                "tailwind": "3.x",
                "alpine":   "3.x",
            }
        },
        "summary": {
            "blade_components":     len([c for c in component_catalog if "livewire" not in c["type"] or not c["livewire_component"]]),
            "livewire_components":  len([c for c in component_catalog if c["livewire_component"]]),
            "color_palettes":       len(color_tokens),
            "font_families":        len(fonts),
            "interaction_patterns": len(interactions),
        },
        "tokens": {
            "colors":       color_tokens,
            "typography":   typography,
            "spacing":      spacing,
            "borderRadius": border_radius,
            "shadows":      shadows,
        },
        "components":    component_catalog,
        "interactions":  interactions,
        "install": {
            "strategy":          "orchestrated_copy",
            "conflict_strategy": "prompt",
            "post_install":      ["npm run build", "php artisan view:clear"],
        }
    }

    output_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = output_dir / "design-system.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False))

    return manifest


def infer_variants(component_name: str) -> list:
    """Infere variantes padrão com base no tipo de componente."""
    variant_map = {
        "button":   ["primary", "secondary", "ghost", "danger"],
        "alert":    ["info", "success", "warning", "error"],
        "badge":    ["primary", "success", "warning", "error", "neutral"],
        "input":    ["default", "error", "disabled"],
        "card":     ["default", "bordered", "elevated"],
        "toast":    ["info", "success", "warning", "error"],
        "spinner":  ["sm", "md", "lg"],
    }
    return variant_map.get(component_name, ["default"])


def generate_summary_message(manifest: dict) -> str:
    """Gera a mensagem de confirmação que a skill mostrará ao usuário."""
    meta      = manifest.get("meta", {})
    summary   = manifest.get("summary", {})
    tokens    = manifest.get("tokens", {})
    comps     = manifest.get("components", [])
    colors    = tokens.get("colors", {})
    fonts     = tokens.get("typography", {}).get("fonts", {})

    # Agrupar componentes por categoria para o resumo
    by_category = {}
    for comp in comps:
        cat = comp["category"]
        if cat not in by_category:
            by_category[cat] = []
        by_category[cat].append(comp["name"])

    screens_list = meta.get("screens", [])
    screens_str = ", ".join(screens_list[:4])
    if len(screens_list) > 4:
        screens_str += f" +{len(screens_list)-4} mais"

    palettes = list(colors.keys())
    font_names = []
    for stack in fonts.values():
        if isinstance(stack, list) and stack:
            font_names.append(stack[0])

    lines = [
        f'✅ Design system **"{meta.get("name", "Design System")}"** gerado com sucesso!',
        "",
        f"📊 Extraído de **{meta.get('screens_count', len(screens_list))} telas**: {screens_str}",
        "",
        "**Tokens encontrados:**",
    ]

    if palettes:
        lines.append(f"  🎨 {len(palettes)} paletas de cor — `{'`, `'.join(palettes[:5])}`")
    if font_names:
        lines.append(f"  🔤 Tipografia — `{'`, `'.join(font_names[:3])}`")

    blade_count   = summary.get("blade_components", 0)
    lw_count      = summary.get("livewire_components", 0)
    interaction_count = summary.get("interaction_patterns", 0)

    lines += [
        "",
        "**Componentes identificados:**",
    ]
    for cat, names in sorted(by_category.items()):
        lines.append(f"  `{cat}` → {', '.join(names)}")

    if interaction_count:
        lines += ["", f"⚡ {interaction_count} padrões de interação (Alpine.js / Livewire)"]

    lines += [
        "",
        "---",
        "O que deseja fazer?",
        "**[1]** 💾 Salvar o arquivo `design-system.json`",
        "**[2]** 🚀 Aplicar diretamente em um projeto Laravel",
        "**[3]** 👀 Ver o design system completo antes de decidir",
    ]

    return "\n".join(lines)


# ─── Fluxo Stitch ─────────────────────────────────────────────────────────────

def run_stitch_flow(stitch_data: dict, screens_base: Path, work_dir: Path) -> Path:
    """
    Dado que o MCP Stitch já buscou os dados das telas e os salvou em screens_base,
    processa tudo e retorna o caminho do design-system.json.
    """
    project_title = stitch_data.get("title", "Design System")
    project_id    = stitch_data.get("id", "")

    # 1. Analisar telas
    extracted_path = work_dir / "extracted.json"
    code, out, err = run([
        "python3",
        str(SKILL_DIR / "scripts" / "analyze_stitch_screens.py"),
        "--screens-dir",     str(screens_base),
        "--output",          str(extracted_path),
        "--project-id",      project_id,
        "--project-title",   project_title,
    ])
    if code != 0:
        raise RuntimeError(f"Erro na análise das telas: {err}")

    # 2. Construir manifesto
    output_dir = work_dir / "output"
    manifest   = build_design_system_from_extracted(extracted_path, project_title, output_dir)

    return output_dir / "design-system.json", manifest


# ─── Fluxo Local ──────────────────────────────────────────────────────────────

def run_local_flow(project_root: Path, project_name: str, work_dir: Path) -> tuple:
    """
    Escaneia projeto Laravel local e gera design-system.json.
    """
    scripts = SKILL_DIR / "scripts"

    # 1. Tokens Tailwind
    tokens_path = work_dir / "tokens.json"
    run(["python3", str(scripts / "extract_tokens.py"),
         "--project-root", str(project_root),
         "--output", str(tokens_path)])

    # 2. Componentes Blade
    components_path = work_dir / "components.json"
    views_dir = project_root / "resources" / "views"
    if views_dir.exists():
        run(["python3", str(scripts / "scan_components.py"),
             "--views-dir", str(views_dir),
             "--output", str(components_path)])

    # 3. Componentes Livewire
    livewire_path = work_dir / "livewire.json"
    lw_dir = project_root / "app" / "Livewire"
    if lw_dir.exists():
        run(["python3", str(scripts / "scan_livewire.py"),
             "--livewire-dir", str(lw_dir),
             "--output", str(livewire_path)])

    # 4. Build package
    output_dir = work_dir / "output"
    args = [
        "python3", str(scripts / "build_package.py"),
        "--output", str(output_dir),
        "--project-name", project_name,
        "--version", "1.0.0",
    ]
    if tokens_path.exists():      args += ["--tokens", str(tokens_path)]
    if components_path.exists():  args += ["--components", str(components_path)]
    if livewire_path.exists():    args += ["--livewire", str(livewire_path)]

    code, out, err = run(args)
    if code != 0:
        raise RuntimeError(f"Erro no build: {err}")

    manifest_path = output_dir / "design-system.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    return manifest_path, manifest


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode",          choices=["stitch", "local"], required=True)
    parser.add_argument("--stitch-data",   default="{}")
    parser.add_argument("--screens-base",  default="")
    parser.add_argument("--project-root",  default="")
    parser.add_argument("--project-name",  default="Design System")
    parser.add_argument("--save-to",       default="")  # destino final do artefato
    args = parser.parse_args()

    # Criar pasta temporária
    work_dir = Path(tempfile.mkdtemp(prefix="ds-work-"))

    try:
        if args.mode == "stitch":
            stitch_data  = json.loads(args.stitch_data)
            screens_base = Path(args.screens_base)
            manifest_path, manifest = run_stitch_flow(stitch_data, screens_base, work_dir)

        else:  # local
            project_root = Path(args.project_root)
            manifest_path, manifest = run_local_flow(project_root, args.project_name, work_dir)

        # Mover artefato para destino final (se especificado)
        if args.save_to:
            dest = Path(args.save_to)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(manifest_path, dest)
            manifest_path = dest

        # Imprimir resumo para a skill usar
        summary = generate_summary_message(manifest)
        print(summary)
        print(f"\n__ARTIFACT__:{manifest_path}")

    finally:
        # Sempre limpar a pasta temporária
        if work_dir.exists():
            shutil.rmtree(work_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
