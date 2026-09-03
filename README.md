# ⚡ Web Engineering Skills Suite
### *Habilidades de Engenharia de Software e Desenvolvimento Web para Agentes Autônomos de IA*

[![Release](https://img.shields.io/badge/Release-v2.0.1-22c55e.svg?style=flat-square)](https://github.com/nandinhos/skills/releases/tag/v2.0.1)
[![License](https://img.shields.io/badge/License-MIT-3b82f6.svg?style=flat-square)](LICENSE)
[![Standards](https://img.shields.io/badge/Standards-RFC%202119-amber.svg?style=flat-square)](#)
[![Philosophy](https://img.shields.io/badge/Philosophy-Ponytail%20Mode-purple.svg?style=flat-square)](#)
[![Platform](https://img.shields.io/badge/Compatibility-Antigravity%20%7C%20Claude%20%7C%20DSH%20%7C%20Hermes-black.svg?style=flat-square)](#)

> **"Entender muito, construir pouco e entregar certo."**  
> *Uma coleção aberta, determinística e rigorosamente curada de habilidades (skills) que transformam assistentes de IA genéricos em engenheiros sêniores de precisão cirúrgica.*

---

## 🧭 O Manifesto: Ponytail Mode & Engenharia Orientada a Evidências

A maioria das automações de IA sofre de dois extremos: **alucinação prolixa** ou **over-engineering burocrático**. 

Este repositório foi construído sob uma premissa profissional diferente:

1. **Menor Diff Funcional e Seguro:** O código certo não é o que reescreve 50 arquivos; é a alteração atômica que resolve a causa raiz comprovada.
2. **Linguagem Normativa Estrita (RFC 2119):** Todo procedimento é regido por *DEVE*, *NÃO DEVE* e *BLOQUEADO SE*. Se não há evidência empírica, a execução para.
3. **AST a Custo Zero (Graphify):** A IA primeiro compreende o grafo relacional da aplicação via Tree-Sitter (`graphify-out/`), eliminando leituras cegas de código e buscas redundantes.
4. **Grounding Upstream Contínuo (Context7 MCP):** As diretrizes consultam as documentações oficiais recentes para garantir que APIs descontinuadas ou métodos antigos nunca sejam gerados.

```mermaid
flowchart TD
    A[Problema / Demanda Web] --> B[Consulta Relacional AST / Graphify]
    B --> C{Escopo Contido?}
    C -->|Sim 1-3 arquivos| D[Intervenção Cirúrgica Direta: Menor Diff Funcional]
    C -->|Complexo / Arquitetural| E[Ativação de Habilidade Especializada via Gates]
    E --> F[Validação Upstream Context7 MCP]
    D --> G[Verificação de Testes & Prevenção de Regressão]
    F --> G
    G --> H[Memória Persistida via learned-lesson]
```

---

## 💎 Catálogo de Habilidades Ativas (A Suíte de Ouro)

Todas as habilidades abaixo passaram por refatoração profunda, possuem **gates bloqueantes de execução** e operam com qualquer agente moderno de codificação.

### 🏛️ 1. Arquitetura, Domínio & Arqueologia de Código

| Habilidade | Versão | Objetivo & Superpoder |
|---|:---:|---|
| [**`ddd-deep-domain`**](./ddd-deep-domain/SKILL.md) | `v2.0.0` | **Modelagem de Domínio sem "DDD de Teatro":** Conduz a descoberta do modelo mental, Bounded Contexts, agregados e invariantes inegociáveis antes de qualquer linha de código. Produz saídas prontas para o `domain-model.json` e especificações GEARS (`SPEC.md`). |
| [**`repo-reverse-engineering`**](./repo-reverse-engineering/SKILL.md) | `v2.0.0` | **Engenharia Reversa em Sandbox:** Clona repositórios externos em ambiente seguro, reconstrói a topologia do sistema com Graphify AST a custo zero de tokens e produz uma **mini-aula técnica interativa em HTML premium autocontido**. |

---

### 🛡️ 2. Qualidade, Auditoria & Resolução de Problemas

| Habilidade | Versão | Objetivo & Superpoder |
|---|:---:|---|
| [**`systematic-debugging`**](./systematic-debugging/SKILL.md) | `v2.0.0` | **Root Cause Analysis com 5 Gates Bloqueantes:** Elimina o "achismo". O agente só avança mediante provas determinísticas: `TRIAGE` (P0-P3) ➔ `REPRODUCE` (teste que falha) ➔ `ISOLATE` (matriz de hipóteses) ➔ `ROOT CAUSE` (5 porquês) ➔ `FIX & HARDEN` (teste verde). |
| [**`legacy-code-sanitizer`**](./legacy-code-sanitizer/SKILL.md) | `v2.0.0` | **Auditoria de Vulnerabilidades em Código Legado:** Mapeia falhas de segurança (SQLi, XSS, CSRF, RCE), bugs ocultos e N+1 queries. Opera em modo *read-only* estrito e gera um único relatório canônico consolidado (`SANITIZATION-REPORT.md`) com roadmap e score de maturidade. |

---

### 🚀 3. Ecossistema Web Moderno (Laravel 13+, Livewire & Tailwind CSS)

| Habilidade | Versão | Objetivo & Superpoder |
|---|:---:|---|
| [**`laravel-migration-planner`**](./laravel-migration-planner/SKILL.md) | `v2.0.0` | **Modernização Zero-Downtime para Laravel 13 & PHP 8.4+:** Abandona migrações monolíticas e adota o **Strangler Fig Pattern**. Usa APIs nativas enxutas (`bootstrap/app.php`), property hooks do PHP 8.4, anonymous migrations e testes de arquitetura com **Pest v3**. |
| [**`laravel-design-system`**](./laravel-design-system-v3/SKILL.md) | `v3.1.0` | **Extração, Tokens e Catálogo UI:** Detecta dinamicamente a stack do projeto, gerando tokens adaptativos nativos para **Tailwind CSS v4** (`@theme` direto no CSS) ou Tailwind v3 (`tailwind.config.js`). Produz catálogo HTML profissional e temas para Filament v4/v5. |
| [**`laravel-frontend-design`**](./laravel-frontend-design/SKILL.md) | `v2.0.0` | **Vibe Design Engine Anti-Slop:** Extrai o DNA visual de referências HTML ou imagens e gera kits de componentes Blade com `@props` tipados, micro-interações reativas e animações CSS-first com curvas cúbicas refinadas. |

---

### 🧠 4. Inteligência Contínua & Memória Compartilhada

| Habilidade | Versão | Objetivo & Superpoder |
|---|:---:|---|
| [**`learned-lesson`**](./learned-lesson/SKILL.md) | `v2.0.0` | **Persistência de Memória Operacional:** Transforma atritos superados e causas raízes resolvidas em lições canônicas permanentes. Gera payload estruturado em JSON compatível nativamente com o hub MCP do **dev-memory** ou persistência local em Markdown. |

---

## 🛠️ Como Usar no seu Ambiente de Desenvolvimento

O repositório é agnóstico e opera como a **fonte única da verdade** no seu sistema.

```text
~/.claude/skills/ (Repositório Git Central)
       ├── systematic-debugging
       ├── laravel-design-system-v3
       └── ...
       │
       ├─► [Symlink] ➔ ~/.gemini/config/skills/  (Antigravity CLI / agy)
       ├─► [Nativo]  ➔ ~/.claude/skills/         (Claude Code)
       └─► [Presets] ➔ ~/.dsh/.agent-presets/    (DeepSeek Harness)
```

### 1. Clonar o Repositório
```bash
git clone https://github.com/nandinhos/skills.git ~/.claude/skills
```

### 2. Ativar no Google Antigravity (`agy`) / Gemini CLI
Basta criar os links simbólicos das habilidades que deseja carregar globalmente:
```bash
# Exemplo: Ativar todas as 8 skills de ouro no Antigravity:
mkdir -p ~/.gemini/config/skills
for skill in systematic-debugging ddd-deep-domain legacy-code-sanitizer repo-reverse-engineering laravel-migration-planner laravel-design-system-v3 laravel-frontend-design learned-lesson; do
  ln -sfn "$HOME/.claude/skills/$skill" "$HOME/.gemini/config/skills/$skill"
done
```

### 3. Usar com Claude Code
O Claude Code lê nativamente a pasta `~/.claude/skills/`. Qualquer comando ou menção de contexto (ex: *"analise este repositório"* ou *"debugue este comportamento inesperado"*) ativa automaticamente as skills correspondentes via progressive disclosure.

---

## 🤝 Governança e Padrão de Contribuição

Este espaço de compartilhamento adota uma política de **Curadoria Estrita ("Apenas o Ouro")**:

* **Proibido Código Quebrado:** Nenhuma skill pode depender de scripts locais inexistentes ou caminhos fixos de uma única máquina.
* **Proibido AI Slop:** Skills de design devem produzir interfaces exclusivas, rejeitando layouts previsíveis de templates de IA.
* **Auto-Atualização Upstream:** Toda skill de framework deve incorporar checagem de versão recente e validação contra documentação oficial (Context7 MCP).
* **Idempotência e Segurança:** Toda análise deve rodar em modo *read-only* antes de propor qualquer mutação no disco.

---

<div align="center">
  <sub>Construído e compartilhado com carinho por <b>Nando Dev</b> para a comunidade de desenvolvedores web.</sub><br>
  <sub><i>"Simplicidade não é fazer menos análise. É usar toda a análise para fazer apenas o necessário."</i></sub>
</div>
