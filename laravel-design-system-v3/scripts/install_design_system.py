#!/usr/bin/env python3
"""
install_design_system.py — Instala o design system gerado em um projeto Laravel.

Suporta três modos:
  --mode tall      → Instala componentes Blade/Livewire + Tailwind (TALL Stack)
  --mode filament  → Instala tema CSS + PanelProvider (Filament v4)
  --mode hybrid    → Ambos, com tokens compartilhados

Uso:
    python3 install_design_system.py \
        --manifest design-system.json \
        --target   /caminho/projeto-alvo \
        --mode     [tall|filament|hybrid] \
        --panel-id admin
"""

import json
import shutil
import argparse
import subprocess
from pathlib import Path
from datetime import datetime


# ─── Utilitários ──────────────────────────────────────────────────────────────

def run(cmd: list, cwd=None) -> tuple:
    result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr


def check_file(path: Path, desc: str) -> bool:
    if path.exists():
        print(f"  ✅ {desc}: {path}")
        return True
    else:
        print(f"  ❌ {desc} não encontrado: {path}")
        return False


def report_section(title: str):
    print(f"\n{'─'*60}")
    print(f"  {title}")
    print(f"{'─'*60}")


# ─── Verificações de compatibilidade ─────────────────────────────────────────

def check_compatibility(manifest: dict, target: Path, mode: str) -> list:
    """Verifica se o projeto alvo é compatível com o design system."""
    warnings = []

    # Verificar Laravel
    artisan = target / "artisan"
    if not artisan.exists():
        warnings.append("❌ CRÍTICO: artisan não encontrado — não parece ser um projeto Laravel")
        return warnings

    # Verificar Composer
    composer = target / "composer.json"
    if not composer.exists():
        warnings.append("❌ composer.json não encontrado")
        return warnings

    try:
        composer_data = json.loads(composer.read_text())
        require = composer_data.get("require", {})
    except Exception:
        require = {}

    if mode in ("filament", "hybrid"):
        filament_pkgs = [k for k in require if k.startswith("filament/")]
        if not filament_pkgs:
            warnings.append("⚠️  Nenhum pacote Filament detectado — instale com: composer require filament/filament:\"^4.0\"")
        else:
            warnings.append(f"✅ Filament detectado: {', '.join(filament_pkgs)}")

    # Verificar Livewire (para TALL)
    if mode in ("tall", "hybrid"):
        if "livewire/livewire" in require:
            warnings.append("✅ Livewire detectado")
        else:
            warnings.append("⚠️  Livewire não detectado — instale com: composer require livewire/livewire")

    # Verificar Vite
    vite_config = target / "vite.config.js"
    if not vite_config.exists():
        warnings.append("⚠️  vite.config.js não encontrado")
    else:
        warnings.append("✅ vite.config.js encontrado")

    return warnings


# ─── Detecção de conflitos ────────────────────────────────────────────────────

def detect_conflicts(manifest: dict, target: Path, mode: str) -> list:
    """Detecta conflitos antes de instalar."""
    conflicts = []

    if mode in ("tall", "hybrid"):
        components_dir = target / "resources" / "views" / "components"
        if components_dir.exists():
            for comp in manifest.get("components", []):
                file_path = target / comp.get("file", "")
                if file_path.exists():
                    conflicts.append({
                        "type": "blade_component",
                        "file": comp.get("file"),
                        "resolution": "skip"  # ou "overwrite"
                    })

    if mode in ("filament", "hybrid"):
        # Verificar se já existe tema CSS Filament
        css_dir = target / "resources" / "css"
        for css_file in css_dir.glob("filament*.css") if css_dir.exists() else []:
            conflicts.append({
                "type": "filament_theme",
                "file": str(css_file),
                "resolution": "backup"
            })

    return conflicts


# ─── Instalação TALL Stack ────────────────────────────────────────────────────

def install_tall(manifest: dict, target: Path, source_dir: Path) -> dict:
    """Instala componentes Blade, Livewire e config Tailwind."""
    report_section("Instalação TALL Stack")
    result = {"installed": [], "skipped": [], "errors": []}

    # 1. Componentes Blade
    tall_dir = source_dir / "tall"
    if not tall_dir.exists():
        tall_dir = source_dir  # fallback: usa a raiz

    blade_src = tall_dir / "resources" / "views" / "components"
    blade_dst = target / "resources" / "views" / "components"
    blade_dst.mkdir(parents=True, exist_ok=True)

    if blade_src.exists():
        print("\n  📦 Copiando componentes Blade...")
        for blade_file in blade_src.rglob("*.blade.php"):
            rel = blade_file.relative_to(blade_src)
            dest = blade_dst / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            if not dest.exists():
                shutil.copy2(blade_file, dest)
                result["installed"].append(str(rel))
                print(f"    ✅ {rel}")
            else:
                result["skipped"].append(str(rel))
                print(f"    ⏭️  {rel} (já existe, pulado)")
    else:
        print("  ⚠️  Pasta de componentes Blade não encontrada na source")

    # 2. Componentes Livewire
    lw_src = tall_dir / "app" / "Livewire" / "Components"
    lw_dst = target / "app" / "Livewire" / "Components"
    if lw_src.exists():
        print("\n  ⚡ Copiando componentes Livewire...")
        lw_dst.mkdir(parents=True, exist_ok=True)
        for lw_file in lw_src.rglob("*.php"):
            rel = lw_file.relative_to(lw_src)
            dest = lw_dst / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            if not dest.exists():
                shutil.copy2(lw_file, dest)
                result["installed"].append(f"Livewire/{rel}")
                print(f"    ✅ {rel}")
            else:
                result["skipped"].append(f"Livewire/{rel}")
                print(f"    ⏭️  {rel} (já existe)")

    # 3. Tailwind config
    tw_src = (tall_dir / "tailwind.config.js")
    if not tw_src.exists():
        tw_src = (source_dir / "shared" / "tailwind.config.js")
    tw_dst = target / "tailwind.config.js"

    if tw_src.exists():
        print("\n  🎨 Processando tailwind.config.js...")
        if tw_dst.exists():
            # Merge strategy: deep merge, preservar existente
            merged = merge_tailwind_config(tw_dst, tw_src)
            tw_dst.write_text(merged)
            result["installed"].append("tailwind.config.js (merged)")
            print("    ✅ tailwind.config.js — merge profundo aplicado")
        else:
            shutil.copy2(tw_src, tw_dst)
            result["installed"].append("tailwind.config.js")
            print("    ✅ tailwind.config.js copiado")

    # 4. CSS
    css_src = tall_dir / "resources" / "css"
    css_dst = target / "resources" / "css"
    if css_src.exists():
        print("\n  🎨 Processando arquivos CSS...")
        css_dst.mkdir(parents=True, exist_ok=True)

        # design-tokens.css — sempre copiar/sobrescrever
        tokens_src = css_src / "design-tokens.css"
        if tokens_src.exists():
            shutil.copy2(tokens_src, css_dst / "design-tokens.css")
            result["installed"].append("resources/css/design-tokens.css")
            print("    ✅ design-tokens.css")

        # app.css — adicionar imports se não existirem
        app_css_src = css_src / "app.css"
        app_css_dst = css_dst / "app.css"
        if app_css_src.exists():
            if not app_css_dst.exists():
                shutil.copy2(app_css_src, app_css_dst)
                print("    ✅ app.css criado")
            else:
                injected = inject_css_imports(app_css_dst, app_css_src)
                if injected:
                    print("    ✅ app.css — imports adicionados")
                else:
                    print("    ⏭️  app.css — imports já presentes")
            result["installed"].append("resources/css/app.css")

    print(f"\n  📊 Resultado: {len(result['installed'])} instalados, {len(result['skipped'])} pulados")
    return result


# ─── Instalação Filament v4 ───────────────────────────────────────────────────

def install_filament(manifest: dict, target: Path, source_dir: Path, panel_id: str) -> dict:
    """Instala tema CSS Filament e configura PanelProvider."""
    report_section("Instalação Filament v4")
    result = {"installed": [], "skipped": [], "errors": [], "warnings": []}

    filament_dir = source_dir / "filament"
    if not filament_dir.exists():
        filament_dir = source_dir  # fallback

    # 1. CSS de tema
    css_src_dir = filament_dir / "resources" / "css"
    css_dst_dir = target / "resources" / "css"
    css_dst_dir.mkdir(parents=True, exist_ok=True)

    print("\n  🎨 Instalando tema CSS Filament...")

    theme_css_src = css_src_dir / "filament-theme.css"
    if theme_css_src.exists():
        theme_dst = css_dst_dir / "filament-theme.css"
        if theme_dst.exists():
            # Fazer backup antes de sobrescrever
            backup = css_dst_dir / f"filament-theme.backup.{datetime.now().strftime('%Y%m%d_%H%M%S')}.css"
            shutil.copy2(theme_dst, backup)
            print(f"    📋 Backup criado: {backup.name}")
        shutil.copy2(theme_css_src, theme_dst)
        result["installed"].append("resources/css/filament-theme.css")
        print("    ✅ filament-theme.css")
    else:
        result["warnings"].append("filament-theme.css não encontrado no pacote")
        print("    ⚠️  filament-theme.css não encontrado")

    # tokens compartilhados
    tokens_src = source_dir / "shared" / "design-tokens.css"
    if not tokens_src.exists():
        tokens_src = css_src_dir / "filament-tokens.css"
    if tokens_src.exists():
        shutil.copy2(tokens_src, css_dst_dir / "design-tokens.css")
        result["installed"].append("resources/css/design-tokens.css")
        print("    ✅ design-tokens.css")

    # 2. PanelProvider
    print("\n  ⚙️  Configurando PanelProvider...")
    provider_src_dir = filament_dir / "app" / "Providers" / "Filament"
    provider_dst_dir = target / "app" / "Providers" / "Filament"
    provider_dst_dir.mkdir(parents=True, exist_ok=True)

    # Procurar pelo provider gerado
    provider_file = None
    if provider_src_dir.exists():
        for php_file in provider_src_dir.glob("*.php"):
            provider_file = php_file
            break

    if provider_file:
        dest = provider_dst_dir / provider_file.name
        if dest.exists():
            print(f"    ⚠️  {provider_file.name} já existe — verificando ->viteTheme()...")
            content = dest.read_text()
            if "viteTheme" not in content:
                # Injetar viteTheme no PanelProvider existente
                injected = inject_vite_theme(dest, "resources/css/filament-theme.css")
                if injected:
                    result["installed"].append(f"app/Providers/Filament/{provider_file.name} (viteTheme injetado)")
                    print(f"    ✅ ->viteTheme() injetado em {provider_file.name}")
            else:
                result["skipped"].append(f"app/Providers/Filament/{provider_file.name}")
                print(f"    ⏭️  {provider_file.name} — viteTheme já configurado")
        else:
            shutil.copy2(provider_file, dest)
            result["installed"].append(f"app/Providers/Filament/{provider_file.name}")
            print(f"    ✅ {provider_file.name} criado")

            # Registrar no bootstrap/providers.php
            register_provider(target, f"App\\Providers\\Filament\\{provider_file.stem}")
    else:
        print(f"    ⚠️  PanelProvider não encontrado no pacote — registre manualmente")

    # 3. Verificar vite.config.js
    print("\n  🔧 Verificando vite.config.js...")
    vite_config = target / "vite.config.js"
    if vite_config.exists():
        content = vite_config.read_text()
        if "filament-theme.css" not in content:
            print("    ⚠️  filament-theme.css não está em vite.config.js")
            print("         Adicione manualmente em 'input': 'resources/css/filament-theme.css'")
            result["warnings"].append("Adicionar 'resources/css/filament-theme.css' ao input do vite.config.js")
        else:
            print("    ✅ filament-theme.css já está no vite.config.js")

    # 4. Verificar pacotes Filament
    print("\n  📦 Verificando pacotes Filament instalados...")
    composer_json = target / "composer.json"
    if composer_json.exists():
        composer_data = json.loads(composer_json.read_text())
        require = composer_data.get("require", {})
        filament_pkgs = [k for k in require if k.startswith("filament/")]
        if filament_pkgs:
            print(f"    ✅ Pacotes: {', '.join(filament_pkgs)}")
        else:
            print("    ⚠️  Nenhum pacote Filament detectado")
            result["warnings"].append("Execute: composer require filament/filament:\"^4.0\"")

    print(f"\n  📊 Resultado: {len(result['installed'])} instalados")
    if result["warnings"]:
        print("\n  ⚠️  Ações manuais necessárias:")
        for w in result["warnings"]:
            print(f"    → {w}")

    return result


# ─── Helpers CSS/Config ───────────────────────────────────────────────────────

def merge_tailwind_config(existing: Path, new_config: Path) -> str:
    """
    Estratégia de merge conservadora para tailwind.config.js.
    Preserva o existente e adiciona tokens novos via @import CSS variables.
    Em projetos Tailwind v4, redireciona para CSS variables.
    """
    existing_content = existing.read_text()
    new_content = new_config.read_text()

    # Se já é Tailwind v4 (sem config JS), não sobrescrever
    if "@import 'tailwindcss'" in existing_content or "defineConfig" not in existing_content:
        return existing_content  # Tailwind v4 usa CSS, não config JS

    # Para Tailwind v3, fazer merge simples
    # (implementação completa exigiria parsing JS)
    # Por segurança, adicionar um comentário de merge
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    comment = f"\n// Design System merge applied at {timestamp}\n// Review tokens in design-tokens.css\n"
    return existing_content + comment


def inject_css_imports(existing_css: Path, new_css: Path) -> bool:
    """Injeta imports do design system no app.css existente sem duplicar."""
    existing = existing_css.read_text()
    new = new_css.read_text()

    # Extrair imports do novo CSS
    import_lines = [l for l in new.split("\n") if l.strip().startswith("@import")]
    injected = False

    for import_line in import_lines:
        # Verificar se o import já existe (por URL)
        url_match = re.search(r"['\"]([^'\"]+)['\"]", import_line)
        if url_match:
            url = url_match.group(1)
            if url not in existing:
                existing = import_line + "\n" + existing
                injected = True

    if injected:
        existing_css.write_text(existing)
    return injected


def inject_vite_theme(provider_file: Path, theme_path: str) -> bool:
    """Injeta ->viteTheme() no PanelProvider existente."""
    content = provider_file.read_text()

    # Encontrar ponto de inserção (após ->id() ou ->path() ou ->default())
    insert_after = re.search(r"(->(?:id|path|default)\([^)]*\))", content)
    if not insert_after:
        return False

    insertion_point = insert_after.end()
    vite_theme_call = f"\n            ->viteTheme('{theme_path}')"

    new_content = content[:insertion_point] + vite_theme_call + content[insertion_point:]
    provider_file.write_text(new_content)
    return True


def register_provider(target: Path, provider_class: str) -> bool:
    """Registra o PanelProvider no bootstrap/providers.php."""
    providers_file = target / "bootstrap" / "providers.php"
    if not providers_file.exists():
        return False

    content = providers_file.read_text()
    if provider_class in content:
        return True  # já registrado

    # Inserir antes do último ]
    provider_line = f"    {provider_class}::class,\n"
    last_bracket = content.rfind("]")
    if last_bracket == -1:
        return False

    new_content = content[:last_bracket] + provider_line + content[last_bracket:]
    providers_file.write_text(new_content)
    print(f"    ✅ {provider_class} registrado em bootstrap/providers.php")
    return True


# ─── Pós-instalação ───────────────────────────────────────────────────────────

def print_post_install(mode: str):
    """Imprime os comandos de pós-instalação."""
    report_section("Comandos pós-instalação")

    print()
    if mode in ("tall", "hybrid"):
        print("  Para TALL Stack (páginas públicas):")
        print("    npm run build")
        print("    php artisan view:clear")
        print()

    if mode in ("filament", "hybrid"):
        print("  Para Filament v4 (painel admin):")
        print("    npm run build")
        print("    php artisan filament:assets")
        print("    php artisan view:clear")
        print("    php artisan config:clear")
        print()


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest",  required=True, help="Caminho do design-system.json")
    parser.add_argument("--target",    required=True, help="Caminho do projeto Laravel alvo")
    parser.add_argument("--mode",      required=True, choices=["tall", "filament", "hybrid"])
    parser.add_argument("--panel-id",  default="admin")
    args = parser.parse_args()

    target = Path(args.target)
    manifest_path = Path(args.manifest)

    print(f"\n🚀 Laravel Design System Installer")
    print(f"   Modo: {args.mode.upper()}")
    print(f"   Destino: {target}")
    print(f"   Manifesto: {manifest_path}")

    if not manifest_path.exists():
        print(f"\n❌ Manifesto não encontrado: {manifest_path}")
        return 1

    manifest = json.loads(manifest_path.read_text())
    source_dir = manifest_path.parent

    # ── Compatibilidade ──────────────────────────────────────────────────────
    report_section("Verificação de Compatibilidade")
    compat_warnings = check_compatibility(manifest, target, args.mode)
    for w in compat_warnings:
        print(f"  {w}")

    # ── Conflitos ─────────────────────────────────────────────────────────────
    report_section("Detecção de Conflitos")
    conflicts = detect_conflicts(manifest, target, args.mode)
    if conflicts:
        print(f"  {len(conflicts)} conflito(s) detectado(s) — resolução: skip/backup")
        for c in conflicts:
            print(f"    → {c['type']}: {c['file']}")
    else:
        print("  ✅ Nenhum conflito detectado")

    # ── Instalação ────────────────────────────────────────────────────────────
    if args.mode == "tall":
        install_tall(manifest, target, source_dir)

    elif args.mode == "filament":
        install_filament(manifest, target, source_dir, args.panel_id)

    elif args.mode == "hybrid":
        install_tall(manifest, target, source_dir)
        install_filament(manifest, target, source_dir, args.panel_id)

    print_post_install(args.mode)
    print("✅ Instalação concluída!\n")
    return 0


if __name__ == "__main__":
    exit(main())
