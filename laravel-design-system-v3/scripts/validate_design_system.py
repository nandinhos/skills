#!/usr/bin/env python3
"""
validate_design_system.py — Valida instalação do design system em projeto Laravel
Laravel Design System Skill — Fase 4: Validação pós-instalação

Uso:
    python validate_design_system.py \
        --target /path/to/target-project \
        --manifest design-system.json
"""

import json
import sys
import argparse
from pathlib import Path


class Colors:
    OK      = "\033[92m"
    WARN    = "\033[93m"
    ERR     = "\033[91m"
    BLUE    = "\033[94m"
    RESET   = "\033[0m"
    BOLD    = "\033[1m"


def ok(msg):   print(f"  {Colors.OK}✅{Colors.RESET} {msg}")
def warn(msg): print(f"  {Colors.WARN}⚠️ {Colors.RESET} {msg}")
def err(msg):  print(f"  {Colors.ERR}❌{Colors.RESET} {msg}")
def info(msg): print(f"  {Colors.BLUE}ℹ️ {Colors.RESET} {msg}")


def check_laravel_structure(target: Path) -> dict:
    """Verifica se o target é um projeto Laravel válido."""
    result = {"valid": True, "version": "unknown", "issues": []}

    required = [
        "artisan",
        "composer.json",
        "resources/views",
        "app",
    ]

    for r in required:
        if not (target / r).exists():
            result["issues"].append(f"Não encontrado: {r}")
            result["valid"] = False

    # Tentar detectar versão Laravel
    composer_path = target / "composer.json"
    if composer_path.exists():
        try:
            composer = json.loads(composer_path.read_text())
            result["version"] = composer.get("require", {}).get("laravel/framework", "unknown")
            result["livewire"] = composer.get("require", {}).get("livewire/livewire", "unknown")
        except:
            pass

    return result


def check_tailwind(target: Path, manifest: dict) -> dict:
    """Verifica se tailwind.config.js está mesclado corretamente."""
    result = {"merged": False, "missing_tokens": [], "conflicts": []}

    config_path = target / "tailwind.config.js"
    if not config_path.exists():
        result["missing_tokens"].append("tailwind.config.js não encontrado")
        return result

    content = config_path.read_text()

    # Verificar tokens de cores do design system
    manifest_tokens = manifest.get("tokens", {}).get("tokens", {}).get("colors", {})
    for palette in manifest_tokens.keys():
        if palette == "semantic":
            continue
        if palette not in content:
            result["missing_tokens"].append(f"Cor '{palette}' não encontrada no config")

    result["merged"] = len(result["missing_tokens"]) == 0
    return result


def check_components(target: Path, manifest: dict) -> dict:
    """Verifica quais componentes foram instalados."""
    result = {"installed": [], "missing": [], "coverage": 0.0}

    components = manifest.get("components", {}).get("components", [])
    if not components:
        return result

    for comp in components:
        comp_file = comp.get("file", "")
        target_path = target / "resources" / "views" / "components" / comp_file

        if target_path.exists():
            result["installed"].append(comp["name"])
        else:
            result["missing"].append(comp["name"])

    total = len(components)
    if total > 0:
        result["coverage"] = len(result["installed"]) / total * 100

    return result


def check_livewire_components(target: Path, manifest: dict) -> dict:
    """Verifica componentes Livewire instalados."""
    result = {"installed": [], "missing": []}

    lw_components = manifest.get("livewire", {}).get("components", [])
    for comp in lw_components:
        comp_file = comp.get("file", "")
        target_path = target / "app" / "Livewire" / "Components" / comp_file

        if target_path.exists():
            result["installed"].append(comp["name"])
        else:
            result["missing"].append(comp["name"])

    return result


def check_css(target: Path) -> dict:
    """Verifica se os arquivos CSS foram gerados/importados."""
    result = {"app_css": False, "tokens_css": False, "issues": []}

    app_css = target / "resources" / "css" / "app.css"
    tokens_css = target / "resources" / "css" / "design-tokens.css"

    if app_css.exists():
        result["app_css"] = True
        content = app_css.read_text()
        if "design-tokens.css" not in content:
            result["issues"].append("app.css não importa design-tokens.css")
    else:
        result["issues"].append("resources/css/app.css não encontrado")

    result["tokens_css"] = tokens_css.exists()
    if not result["tokens_css"]:
        result["issues"].append("resources/css/design-tokens.css não encontrado")

    return result


def generate_report(
    target: Path,
    laravel: dict,
    tailwind: dict,
    components: dict,
    livewire_check: dict,
    css: dict,
) -> None:
    """Imprime relatório completo de validação."""

    print(f"\n{Colors.BOLD}{'='*60}{Colors.RESET}")
    print(f"{Colors.BOLD}  Relatório de Validação — Design System{Colors.RESET}")
    print(f"{Colors.BOLD}{'='*60}{Colors.RESET}")
    print(f"  Projeto: {target}")
    print(f"{'='*60}\n")

    # 1. Projeto Laravel
    print(f"{Colors.BOLD}1. Estrutura Laravel{Colors.RESET}")
    if laravel["valid"]:
        ok(f"Projeto Laravel válido (framework: {laravel.get('version', '?')})")
        if laravel.get("livewire"):
            ok(f"Livewire detectado: {laravel['livewire']}")
    else:
        for issue in laravel["issues"]:
            err(issue)
    print()

    # 2. Tailwind
    print(f"{Colors.BOLD}2. Tailwind Config{Colors.RESET}")
    if tailwind["merged"]:
        ok("tailwind.config.js contém todos os tokens do design system")
    else:
        for token in tailwind["missing_tokens"]:
            warn(token)
    print()

    # 3. Componentes Blade
    print(f"{Colors.BOLD}3. Componentes Blade{Colors.RESET}")
    total_blade = len(components["installed"]) + len(components["missing"])
    if total_blade > 0:
        ok(f"{len(components['installed'])}/{total_blade} instalados ({components['coverage']:.0f}%)")
        if components["missing"]:
            for m in components["missing"][:5]:
                warn(f"Não encontrado: {m}")
            if len(components["missing"]) > 5:
                warn(f"  ... e mais {len(components['missing'])-5} componente(s)")
    else:
        info("Nenhum componente Blade no manifesto")
    print()

    # 4. Componentes Livewire
    print(f"{Colors.BOLD}4. Componentes Livewire{Colors.RESET}")
    total_lw = len(livewire_check["installed"]) + len(livewire_check["missing"])
    if total_lw > 0:
        ok(f"{len(livewire_check['installed'])}/{total_lw} instalados")
        for m in livewire_check["missing"]:
            warn(f"Não encontrado: {m}")
    else:
        info("Nenhum componente Livewire no manifesto")
    print()

    # 5. CSS
    print(f"{Colors.BOLD}5. Assets CSS{Colors.RESET}")
    if css["app_css"]:    ok("app.css encontrado")
    else:                  err("app.css não encontrado")
    if css["tokens_css"]: ok("design-tokens.css encontrado")
    else:                  warn("design-tokens.css não encontrado")
    for issue in css["issues"]:
        warn(issue)
    print()

    # Resumo
    print(f"{Colors.BOLD}{'='*60}{Colors.RESET}")
    issues = (
        len([i for i in laravel["issues"]]) +
        len(tailwind["missing_tokens"]) +
        len(components["missing"]) +
        len(livewire_check["missing"]) +
        len(css["issues"])
    )

    if issues == 0:
        print(f"{Colors.OK}{Colors.BOLD}  ✅ Design system instalado com sucesso!{Colors.RESET}")
    elif issues <= 3:
        print(f"{Colors.WARN}{Colors.BOLD}  ⚠️  Instalação parcial — {issues} problema(s) menores{Colors.RESET}")
    else:
        print(f"{Colors.ERR}{Colors.BOLD}  ❌ Instalação incompleta — {issues} problema(s) encontrados{Colors.RESET}")
    print(f"{Colors.BOLD}{'='*60}{Colors.RESET}\n")


def main():
    parser = argparse.ArgumentParser(description="Validar instalação do Design System")
    parser.add_argument("--target",   required=True, help="Caminho do projeto Laravel alvo")
    parser.add_argument("--manifest", default="design-system.json", help="Manifesto JSON")
    args = parser.parse_args()

    target = Path(args.target)
    if not target.exists():
        print(f"❌ Diretório não encontrado: {target}")
        sys.exit(1)

    # Carregar manifesto
    manifest_path = Path(args.manifest)
    if not manifest_path.exists():
        print(f"❌ Manifesto não encontrado: {manifest_path}")
        sys.exit(1)

    manifest = json.loads(manifest_path.read_text())

    # Executar verificações
    laravel   = check_laravel_structure(target)
    tailwind  = check_tailwind(target, manifest)
    comps     = check_components(target, manifest)
    lw_check  = check_livewire_components(target, manifest)
    css       = check_css(target)

    generate_report(target, laravel, tailwind, comps, lw_check, css)


if __name__ == "__main__":
    main()
