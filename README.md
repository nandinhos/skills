# 🧠 Engenharia de Skills para Agentes de IA (Suíte v2.0)
### *Curadoria Canônica de Habilidades Determinísticas para Antigravity CLI, Claude Code, DSH & Hermes*

> **Filosofia Central (Senior Minimalista / Ponytail Mode):**  
> *"Entender muito, construir pouco e entregar certo."*  
> O menor diff funcional e seguro vence. Sem alucinações, sem frameworks especulativos, com evidências verificáveis (**RFC 2119**).

---

## 💎 A Suíte de Ouro Ativa (v2.0)

Este repositório adota um modelo de **divulgação progressiva e curadoria estrita**. Apenas skills que passaram por revisão profunda de código, alinhamento upstream com documentações oficiais e testes determinísticos são publicadas.

| Skill | Versão | Domínio | Destaque Técnico |
|---|:---:|---|---|
| [**`systematic-debugging`**](./systematic-debugging/SKILL.md) | `v2.0.0` | **RCA & Qualidade** | 5 Gates bloqueantes determinísticos RFC 2119 (`TRIAGE` ➔ `REPRODUCE` ➔ `ISOLATE` ➔ `ROOT CAUSE` ➔ `FIX & HARDEN`). |
| [**`ddd-deep-domain`**](./ddd-deep-domain/SKILL.md) | `v2.0.0` | **Modelagem de Domínio** | Agnóstica e pura. Mapeia linguagem ubíqua, agregados e invariantes. Alimenta diretamente o `domain-model.json` e o `SPEC.md` (GEARS). |
| [**`legacy-code-sanitizer`**](./legacy-code-sanitizer/SKILL.md) | `v2.0.0` | **Segurança & Auditoria** | Auditoria read-only cirúrgica. Combina Graphify AST (God-nodes), taxonomia formal (SEC/BUG/CSM/PER) e validação de código via Context7 MCP. |
| [**`repo-reverse-engineering`**](./repo-reverse-engineering/SKILL.md) | `v2.0.0` | **Arqueologia de Código** | Sandbox seguro para análise de código não-confiável. Acelerado por Graphify AST (zero LLM tokens) e gera uma mini-aula HTML premium autocontida. |
| [**`laravel-migration-planner`**](./laravel-migration-planner/SKILL.md) | `v2.0.0` | **Arquitetura & Upgrades** | Modernização para Laravel 13 Estável / PHP 8.4+, Strangler Fig Pattern (Zero-Downtime), checagem dinâmica via Context7 e Pest v3 Arch Tests. |
| [**`laravel-design-system`**](./laravel-design-system-v3/SKILL.md) | `v3.1.0` | **UI Architecture & Tokens** | Detecção dinâmica de versão upstream via Context7, suporte nativo a Tailwind v4 (`@theme`) e v3, temas para Filament (v4/v5) e catálogo HTML. |
| [**`laravel-frontend-design`**](./laravel-frontend-design/SKILL.md) | `v2.0.0` | **Vibe Design & Micro-motion** | Estética anti-slop, micro-interações CSS-first, componentes Blade com `@props` tipados e injeção de tokens Tailwind v4/v3. |
| [**`learned-lesson`**](./learned-lesson/SKILL.md) | `v2.0.0` | **Memória & Aprendizado** | Motor agnóstico de captura de aprendizados e regras de ouro com payload JSON nativo para o hub de conhecimento **dev-memory**. |

---

## 🚀 Como Integrar nos seus Agentes

### 1. Antigravity CLI (`agy`) / Gemini CLI
Basta criar links simbólicos das skills para a pasta global de skills:
```bash
ln -s ~/.claude/skills/<nome-da-skill> ~/.gemini/config/skills/<nome-da-skill>
```

### 2. Claude Code
As skills já residem nativamente na pasta `~/.claude/skills/` e são descobertas automaticamente pelo assistente.

### 3. DeepSeek Harness (DSH)
Vincule o diretório das skills ao profile desejado em `~/.dsh/profiles/web/` ou como preset em `~/.dsh/.agent-presets/`.

---

## 🛡️ Contribuição e Governança

Novas skills são liberadas incrementalmente após passarem pelo crivo dos **5 critérios inegociáveis**:
1. Linguagem normativa **RFC 2119** (*DEVE, NÃO DEVE, BLOQUEADO SE*).
2. Princípio **Senior Minimalista (Ponytail Mode)**: o menor diff e o menor overhead funcional vencem.
3. Grounding oficial em documentações upstream (via Context7 MCP ou APIs de referência).
4. Sem scripts proprietários que gerem quebra de ambiente em outras máquinas.
5. Contratos de saída claros e auditáveis.

---
*Mantido por Nando Dev (@nandinhos)*
