#!/usr/bin/env python3
"""
scan_filament.py — Escaneia projetos Laravel com Filament v4 instalado.

Detecta: pacotes instalados, panels, resources, pages, widgets, widgets,
temas CSS existentes, e configuração do PanelProvider.

Uso:
    python3 scan_filament.py --project-root /caminho/projeto --output filament.json
"""

import json
import re
import argparse
from pathlib import Path
from datetime import datetime


# ─── Pacotes Filament conhecidos ───────────────────────────────────────────────

FILAMENT_PACKAGES = [
    "filament/filament",
    "filament/tables",
    "filament/forms",
    "filament/schemas",
    "filament/actions",
    "filament/notifications",
    "filament/widgets",
    "filament/infolists",
    "filament/support",
]

# ─── Detecção de pacotes ───────────────────────────────────────────────────────

def detect_installed_packages(project_root: Path) -> dict:
    """Lê composer.json e detecta quais pacotes Filament estão instalados."""
    composer_json = project_root / "composer.json"
    if not composer_json.exists():
        return {"installed": [], "version": None}

    try:
        data = json.loads(composer_json.read_text())
    except Exception:
        return {"installed": [], "version": None}

    all_deps = {}
    all_deps.update(data.get("require", {}))
    all_deps.update(data.get("require-dev", {}))

    installed = []
    version = None
    for pkg in FILAMENT_PACKAGES:
        if pkg in all_deps:
            installed.append(pkg)
            if pkg == "filament/filament":
                version = all_deps[pkg]

    # Tentar detectar versão do composer.lock
    lock_file = project_root / "composer.lock"
    if lock_file.exists() and not version:
        try:
            lock = json.loads(lock_file.read_text())
            for pkg_data in lock.get("packages", []):
                if pkg_data.get("name") in FILAMENT_PACKAGES:
                    version = pkg_data.get("version", "^4.0")
                    break
        except Exception:
            pass

    return {
        "installed": installed,
        "version": version or "^4.0",
        "has_panel_builder": "filament/filament" in installed,
        "standalone_packages": [p for p in installed if p != "filament/filament"],
    }


# ─── Detecção de Panels ───────────────────────────────────────────────────────

def scan_panel_providers(project_root: Path) -> list:
    """Encontra e parseia PanelProviders no projeto."""
    panels = []

    # Locais onde PanelProviders costumam estar
    search_dirs = [
        project_root / "app" / "Providers" / "Filament",
        project_root / "app" / "Providers",
    ]

    for search_dir in search_dirs:
        if not search_dir.exists():
            continue
        for php_file in search_dir.glob("*.php"):
            content = php_file.read_text(encoding="utf-8", errors="ignore")
            if "PanelProvider" not in content and "extends PanelProvider" not in content:
                continue

            panel = {
                "file": str(php_file.relative_to(project_root)),
                "class": php_file.stem,
                "id": None,
                "path": None,
                "vite_theme": None,
                "dark_mode": None,
                "resources": [],
                "pages": [],
                "widgets": [],
                "plugins": [],
                "navigation_groups": [],
            }

            # Extrair id
            id_match = re.search(r"->id\(['\"]([^'\"]+)['\"]\)", content)
            if id_match:
                panel["id"] = id_match.group(1)

            # Extrair path
            path_match = re.search(r"->path\(['\"]([^'\"]+)['\"]\)", content)
            if path_match:
                panel["path"] = path_match.group(1)

            # viteTheme
            vite_match = re.search(r"->viteTheme\(['\"]([^'\"]+)['\"]\)", content)
            if vite_match:
                panel["vite_theme"] = vite_match.group(1)

            # Dark mode
            if "ThemeMode::Dark" in content:
                panel["dark_mode"] = "dark"
            elif "ThemeMode::Light" in content:
                panel["dark_mode"] = "light"
            elif "ThemeMode::System" in content:
                panel["dark_mode"] = "system"

            # Resources registrados
            resources_match = re.search(
                r"->resources\(\s*\[(.*?)\]\s*\)", content, re.DOTALL
            )
            if resources_match:
                panel["resources"] = re.findall(
                    r"([A-Za-z\\]+Resource)::class", resources_match.group(1)
                )

            # Pages registradas
            pages_match = re.search(
                r"->pages\(\s*\[(.*?)\]\s*\)", content, re.DOTALL
            )
            if pages_match:
                panel["pages"] = re.findall(
                    r"([A-Za-z\\]+)::class", pages_match.group(1)
                )

            # Widgets registrados
            widgets_match = re.search(
                r"->widgets\(\s*\[(.*?)\]\s*\)", content, re.DOTALL
            )
            if widgets_match:
                panel["widgets"] = re.findall(
                    r"([A-Za-z\\]+)::class", widgets_match.group(1)
                )

            # Navigation groups
            nav_matches = re.findall(
                r"NavigationGroup::make\(['\"]([^'\"]+)['\"]\)", content
            )
            panel["navigation_groups"] = nav_matches

            panels.append(panel)

    return panels


# ─── Detecção de Resources ─────────────────────────────────────────────────────

def scan_resources(project_root: Path) -> list:
    """Escaneia app/Filament/Resources/ para detectar Resources."""
    resources = []
    resources_dir = project_root / "app" / "Filament" / "Resources"
    if not resources_dir.exists():
        return resources

    for resource_file in resources_dir.rglob("*Resource.php"):
        content = resource_file.read_text(encoding="utf-8", errors="ignore")

        resource = {
            "file":       str(resource_file.relative_to(project_root)),
            "class":      resource_file.stem,
            "model":      None,
            "nav_icon":   None,
            "nav_group":  None,
            "nav_sort":   None,
            "pages":      [],
            "has_schema": False,
            "has_table":  False,
            "columns":    [],
            "filters":    [],
            "actions":    [],
            "soft_deletes": False,
        }

        # Model
        model_match = re.search(r'protected static \?string \$model = ([A-Za-z\\]+)::class', content)
        if model_match:
            cls = model_match.group(1)
            resource["model"] = cls.split("\\")[-1]

        # Navigation
        icon_match = re.search(r"protected static \?string \$navigationIcon = ['\"]([^'\"]+)['\"]", content)
        if icon_match:
            resource["nav_icon"] = icon_match.group(1)

        group_match = re.search(r"protected static \?string \$navigationGroup = ['\"]([^'\"]+)['\"]", content)
        if group_match:
            resource["nav_group"] = group_match.group(1)

        sort_match = re.search(r"protected static \?int \$navigationSort = (\d+)", content)
        if sort_match:
            resource["nav_sort"] = int(sort_match.group(1))

        # Soft deletes
        resource["soft_deletes"] = "SoftDeletes" in content or "RestoreAction" in content

        # Pages detectadas
        pages_match = re.search(r"getPages\(\).*?return \[(.*?)\]", content, re.DOTALL)
        if pages_match:
            resource["pages"] = re.findall(r"['\"](\w+)['\"]\s*=>", pages_match.group(1))

        # Detectar Schema separado (padrão v4)
        resource_parent = resource_file.parent
        schema_dir = resource_parent / "Schemas"
        resource["has_schema"] = schema_dir.exists() and any(schema_dir.glob("*.php"))

        # Detectar Table separada (padrão v4)
        table_dir = resource_parent / "Tables"
        resource["has_table"] = table_dir.exists() and any(table_dir.glob("*.php"))

        # Detectar colunas (se a table está inline no Resource)
        column_pattern = re.compile(r'(TextColumn|BadgeColumn|ImageColumn|IconColumn|ToggleColumn|SelectColumn|DateColumn|DateTimeColumn)::make\([\'"](\w+)[\'"]\)')
        for match in column_pattern.finditer(content):
            resource["columns"].append({
                "type": match.group(1),
                "name": match.group(2),
            })

        # Detectar filtros
        filter_pattern = re.compile(r'(SelectFilter|TernaryFilter|DateFilter|Filter)::make\([\'"](\w+)[\'"]\)')
        for match in filter_pattern.finditer(content):
            resource["filters"].append(match.group(2))

        # Detectar ações
        actions_found = []
        for action in ["EditAction", "DeleteAction", "ViewAction", "RestoreAction", "ForceDeleteAction"]:
            if action in content:
                actions_found.append(action)
        resource["actions"] = actions_found

        resources.append(resource)

    return resources


# ─── Detecção de Pages ─────────────────────────────────────────────────────────

def scan_pages(project_root: Path) -> list:
    """Escaneia app/Filament/Pages/ para detectar Pages customizadas."""
    pages = []
    pages_dir = project_root / "app" / "Filament" / "Pages"
    if not pages_dir.exists():
        return pages

    for page_file in pages_dir.rglob("*.php"):
        content = page_file.read_text(encoding="utf-8", errors="ignore")
        if "extends Page" not in content and "class " not in content:
            continue

        page = {
            "file":     str(page_file.relative_to(project_root)),
            "class":    page_file.stem,
            "nav_icon": None,
            "nav_group": None,
            "route":    None,
            "has_form": "form(Schema" in content or "form(Form" in content,
        }

        icon_match = re.search(r"protected static \?string \$navigationIcon = ['\"]([^'\"]+)['\"]", content)
        if icon_match:
            page["nav_icon"] = icon_match.group(1)

        group_match = re.search(r"protected static \?string \$navigationGroup = ['\"]([^'\"]+)['\"]", content)
        if group_match:
            page["nav_group"] = group_match.group(1)

        route_match = re.search(r"getRoutePath.*?return ['\"]([^'\"]+)['\"]", content)
        if route_match:
            page["route"] = route_match.group(1)

        pages.append(page)

    return pages


# ─── Detecção de Widgets ───────────────────────────────────────────────────────

def scan_widgets(project_root: Path) -> list:
    """Escaneia app/Filament/Widgets/ para detectar Widgets."""
    widgets = []
    widgets_dir = project_root / "app" / "Filament" / "Widgets"
    if not widgets_dir.exists():
        return widgets

    widget_types = {
        "StatsOverviewWidget": "stats_overview",
        "ChartWidget":          "chart",
        "TableWidget":          "table",
    }

    for widget_file in widgets_dir.rglob("*.php"):
        content = widget_file.read_text(encoding="utf-8", errors="ignore")

        widget_type = "custom"
        for class_name, type_key in widget_types.items():
            if class_name in content:
                widget_type = type_key
                break

        widget = {
            "file":    str(widget_file.relative_to(project_root)),
            "class":   widget_file.stem,
            "type":    widget_type,
            "heading": None,
        }

        heading_match = re.search(r"protected static \?string \$heading = ['\"]([^'\"]+)['\"]", content)
        if heading_match:
            widget["heading"] = heading_match.group(1)

        # Para StatsOverview: detectar quantos stats
        if widget_type == "stats_overview":
            stat_count = len(re.findall(r"Stat::make\(", content))
            widget["stat_count"] = stat_count

        # Para Chart: detectar tipo de gráfico
        if widget_type == "chart":
            chart_type_match = re.search(r"return ['\"](\w+)['\"];\s*// getType", content)
            if not chart_type_match:
                chart_type_match = re.search(r"getType.*?return ['\"](\w+)['\"]", content, re.DOTALL)
            widget["chart_type"] = chart_type_match.group(1) if chart_type_match else "line"

        widgets.append(widget)

    return widgets


# ─── Detecção de CSS existente ────────────────────────────────────────────────

def scan_filament_css(project_root: Path) -> dict:
    """Detecta arquivos CSS do Filament já existentes."""
    css_dir = project_root / "resources" / "css"
    result = {
        "filament_theme_files": [],
        "has_tailwind_v4": False,
        "has_filament_imports": False,
        "imports_found": [],
        "has_css_hooks": False,
        "fi_classes_used": [],
    }

    if not css_dir.exists():
        return result

    filament_import_pattern = re.compile(r'@import.*filament')
    fi_class_pattern = re.compile(r'\.fi-[\w-]+')

    for css_file in css_dir.rglob("*.css"):
        content = css_file.read_text(encoding="utf-8", errors="ignore")

        if "filament" in css_file.name.lower() or "theme" in css_file.name.lower():
            result["filament_theme_files"].append(str(css_file.relative_to(project_root)))

        if "@import 'tailwindcss'" in content or '@import "tailwindcss"' in content:
            result["has_tailwind_v4"] = True

        filament_imports = filament_import_pattern.findall(content)
        if filament_imports:
            result["has_filament_imports"] = True
            result["imports_found"].extend(filament_imports)

        fi_classes = set(fi_class_pattern.findall(content))
        if fi_classes:
            result["has_css_hooks"] = True
            result["fi_classes_used"].extend(list(fi_classes))

    result["fi_classes_used"] = list(set(result["fi_classes_used"]))
    return result


# ─── Detecção de vite.config.js ───────────────────────────────────────────────

def scan_vite_config(project_root: Path) -> dict:
    """Analisa vite.config.js para entender a configuração atual."""
    vite_file = project_root / "vite.config.js"
    if not vite_file.exists():
        vite_file = project_root / "vite.config.ts"

    result = {
        "exists": False,
        "has_tailwind_plugin": False,
        "input_files": [],
        "filament_theme_in_input": False,
    }

    if not vite_file.exists():
        return result

    result["exists"] = True
    content = vite_file.read_text(encoding="utf-8", errors="ignore")

    result["has_tailwind_plugin"] = "tailwindcss" in content

    # Extrair arquivos de input
    input_matches = re.findall(r'[\'"]([^\'\"]+\.(?:css|js|ts))[\'"]', content)
    result["input_files"] = input_matches

    result["filament_theme_in_input"] = any(
        "filament" in f or "theme" in f for f in input_matches
    )

    return result


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--output",       required=True)
    args = parser.parse_args()

    project_root = Path(args.project_root)

    print(f"🔍 Escaneando Filament em: {project_root}")

    packages  = detect_installed_packages(project_root)
    panels    = scan_panel_providers(project_root)
    resources = scan_resources(project_root)
    pages     = scan_pages(project_root)
    widgets   = scan_widgets(project_root)
    css       = scan_filament_css(project_root)
    vite      = scan_vite_config(project_root)

    # ── Diagnóstico ──────────────────────────────────────────────────────────
    diagnostics = []

    if not packages["installed"]:
        diagnostics.append("⚠️  Nenhum pacote Filament detectado no composer.json")

    if packages["has_panel_builder"] and not panels:
        diagnostics.append("⚠️  filament/filament instalado mas nenhum PanelProvider encontrado")

    for panel in panels:
        if not panel["vite_theme"]:
            diagnostics.append(f"💡 Painel '{panel['id']}' sem ->viteTheme() — design system pode ser aplicado")
        else:
            diagnostics.append(f"✅ Painel '{panel['id']}' já usa viteTheme: {panel['vite_theme']}")

    if css["has_tailwind_v4"]:
        diagnostics.append("✅ Tailwind v4 detectado nos arquivos CSS")
    else:
        diagnostics.append("💡 Tailwind v4 não detectado — verificar se @import 'tailwindcss' está presente")

    # ── Output ───────────────────────────────────────────────────────────────
    output = {
        "$schema": "laravel-design-system/v1/filament-scan",
        "scanned_at": datetime.now().isoformat(),
        "project_root": str(project_root),
        "packages": packages,
        "panels": panels,
        "resources": resources,
        "pages": pages,
        "widgets": widgets,
        "css": css,
        "vite": vite,
        "diagnostics": diagnostics,
        "summary": {
            "packages_count":   len(packages["installed"]),
            "panels_count":     len(panels),
            "resources_count":  len(resources),
            "pages_count":      len(pages),
            "widgets_count":    len(widgets),
            "has_existing_theme": bool(css["filament_theme_files"]),
            "needs_vite_theme": any(not p["vite_theme"] for p in panels),
        }
    }

    Path(args.output).write_text(json.dumps(output, indent=2, ensure_ascii=False))

    print(f"✅ Scan completo:")
    print(f"   {len(packages['installed'])} pacotes Filament")
    print(f"   {len(panels)} panel(s): {[p['id'] for p in panels]}")
    print(f"   {len(resources)} resources")
    print(f"   {len(pages)} pages customizadas")
    print(f"   {len(widgets)} widgets")
    for d in diagnostics:
        print(f"   {d}")


if __name__ == "__main__":
    main()
