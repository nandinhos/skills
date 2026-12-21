# Template — Documento Técnico (`inventory.md`)

Estrutura de referência para geração de `docs/design-system/inventory.md` (movida da Seção 10 de `SKILL.md`).

## Estrutura obrigatória do documento

```markdown
# Design System — Inventário Técnico
> Projeto: {nome} | Gerado em: {data} | Stack: TALL (Laravel {v} + Livewire {v})

## Sumário Executivo

| Métrica | Valor |
|---------|-------|
| Componentes Blade | {N} |
| Componentes Livewire | {M} |
| Tokens de design | {T} |
| Categorias | {K} |
| Dark mode | sim / não |

Stack: Tailwind CSS v4 · Alpine.js · Livewire 4 · Laravel 12

---

## 1. Tokens de Design

### 1.1 Paleta de Cores

| Token | Valor | Uso |
|-------|-------|-----|
| `--color-primary` | `#B2F142` | Ação principal, CTAs |
| `--color-dark`    | `#0D0D0D` | Texto sobre primary |
| `--color-sidebar` | `var(--color-dark)` | Background sidebar |

### 1.2 Tipografia

| Token | Valor | Uso |
|-------|-------|-----|
| `--font-sans` | `'Inter', ui-sans-serif` | Fonte base |

### 1.3 Radius Tokens

| Token | Valor |
|-------|-------|
| `--radius-2xl` | `1rem` |
| `--radius-3xl` | `1.5rem` |

### 1.4 Utilitários CSS (@utility)

| Classe | Descrição |
|--------|-----------|
| `.text-neon` | Texto com glow neon usando cor primary |
| `.neon-glow` | Box-shadow com halo neon |
| `.neon-border` | Borda neon com box-shadow |

---

## 2. Componentes por Categoria

### 2.1 Actions

#### Button · `<x-button>`
**Arquivo:** `resources/views/components/tall-ui/button.blade.php`
**Descrição:** Botão de ação com variantes, suporte a ícone, e estados.

**Props:**

| Prop | Tipo | Padrão | Valores |
|------|------|--------|---------|
| `variant` | string | `'primary'` | `primary` · `secondary` · `danger` · `icon` |
| `icon` | string\|null | `null` | Nome do ícone (Phosphor / Heroicon) |

**Slots:** `$slot` — conteúdo do botão

**Exemplos:**
```blade
<x-button>Salvar</x-button>
<x-button variant="secondary" icon="pencil">Editar</x-button>
<x-button variant="danger" wire:click="delete">Excluir</x-button>
```

**Variantes visuais:**
- `primary` — bg-primary, text-dark, rounded-full, shadow lime
- `secondary` — bg-white, border zinc-200, hover bg-zinc-50
- `danger` — bg-red-500, text-white, shadow red
- `icon` — círculo 40x40px, border zinc-200

---

[... continua para cada componente ...]
```

## Ordem das seções

1. **Sumário Executivo** — tabela de métricas + stack
2. **Tokens de Design** — cores, tipografia, radius, utilitários CSS
3. **Componentes por categoria** — cada um com props, slots, exemplos, variantes
4. **Componentes Livewire** — props públicas, actions, events, wire: directives
5. **Padrões arquiteturais** — como componentes são usados juntos
6. **Layout System** — app-shell, sidebar, navbar, auth layouts
7. **Guia rápido** — os 5 padrões mais comuns com código

## Documentação de componente Livewire

```markdown
### Contracts Index · `<livewire:contracts.index />`
**Arquivo:** `resources/views/components/contracts/⚡index.blade.php`
**Tipo:** Single-File Livewire Component (VOLT)
**Descrição:** Listagem com filtros, paginação e ações inline.

**Propriedades públicas:**

| Propriedade | Tipo | Padrão | Descrição |
|-------------|------|--------|-----------|
| `search` | string | `''` | Termo de busca |
| `perPage` | int | `15` | Itens por página |

**Actions:**

| Action | Parâmetros | Descrição |
|--------|------------|-----------|
| `delete($id)` | `int $id` | Remove contrato |
| `updatedSearch()` | — | Reseta paginação |

**Eventos emitidos:** `contract-saved`, `contract-deleted`
**Autorização:** Gate `manage-contracts` (roles: ADMIN, RECEIVABLES)

**Exemplo:**
```blade
<livewire:contracts.index />
```
```
