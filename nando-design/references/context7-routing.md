# Context7 Routing

> Como consultar documentação versão-exata via Context7 MCP. Sempre usar Context7 antes de qualquer API de framework.

## Biblioteca

- **Server**: `context7` (MCP server, built-in)
- **Key commands**: `mcp_context7_resolve_library_id`, `mcp_context7_query_docs`

## Fluxo Obrigatório

```
1. Resolver library ID: mcp_context7_resolve_library_id(packageName, query)
2. Se não souber versão: consultar composer.json primeiro
3. Query docs: mcp_context7_query_docs(libraryId, query)
4. Ler resultado
5. Só então escrever código
```

## Tabela de Library IDs

### Laravel

| Versão | Library ID | Benchmark |
|--------|------------|-----------|
| Laravel (genérico) | `/laravel/docs` | 82.72 |
| Laravel + конкретна версія | `/laravel/laravel_framework_11_x` | 85+ |

### Livewire

| Versão | Library ID | Benchmark |
|--------|------------|-----------|
| Livewire v4 | `/websites/livewire_laravel_4_x` | 83.85 |
| Livewire v3 | `/websites/livewire_laravel_3_x` | ~80 |

### Filament

| Versão | Library ID | Benchmark |
|--------|------------|-----------|
| Filament v4 (beta) | `/filamentphp/filament` | 80.53 |
| Filament v3 | `/filamentphp/filament_3_x` | ~80 |

### Tailwind CSS

| Versão | Library ID | Benchmark |
|--------|------------|-----------|
| Tailwind v4 | `/websites/tw_icebreaker_top` | 81.80 |
| Tailwind v3 | `/websites/tailwindcss_3_x` | 83.90 |

### Alpine.js

| Versão | Library ID | Benchmark |
|--------|------------|-----------|
| Alpine.js (genérico) | `/websites/alpinejs` | 82 |

---

## Query Templates

### Livewire — Queries Frequentes

| O que precisa | Query modelo |
|---------------|-------------|
| wire:model | `wire:model livewire v4 lifecycle debounce` |
| wire:click | `wire:click livewire v4 action` |
| Atributos v4 | `#[Livewire\Attributes\On] livewire v4` |
| Lifecycle hooks | `mount render livewire v4 lifecycle` |
| Multiple root element error | `multiple root elements detected v4` |
| JavaScript assets | `livewire v4 javascript assets script` |
| File upload | `file upload wire:model livewire v4` |

### Laravel — Queries Frequentes

| O que precisa | Query modelo |
|---------------|-------------|
| Blade component | `blade component slot laravel v12` |
| Validation | `form validation rule laravel v12` |
| Route | `route model binding laravel v12` |
| Migration | `migration column type laravel v12` |
| Policy/Gate | `policy authorization laravel v12` |
| Session | `session flash message laravel v12` |

### Filament — Queries Frequentes

| O que precisa | Query modelo |
|---------------|-------------|
| Form field | `form field types filament v4` |
| Table column | `table column configuration filament v4` |
| Resource pages | `resource pages custom filament v4` |
| Action | `action modal filament v4` |
| Widget | `widget filament v4` |

### Tailwind — Queries Frequentes

| O que precisa | Query modelo |
|---------------|-------------|
| Arbitrary values | `arbitrary values responsive tailwind v4` |
| @apply | `@apply layer tailwind v4` |
| @layer | `@layer theme configuration tailwind v4` |
| Dark mode | `dark mode variant tailwind v4` |
| Custom utilities | `custom utility function tailwind v4` |
| Grid | `grid layout tailwind v4` |
| Flexbox | `flexbox alignment tailwind v4` |

### Alpine.js — Queries Frequentes

| O que precisa | Query modelo |
|---------------|-------------|
| x-data | `x-data alpine v3 initialization` |
| x-show | `x-show transition alpine v3` |
| $dispatch | `$dispatch event alpine v3` |
| x-for | `x-for loop alpine v3` |
| Deferred | `deferred updates alpine v3` |

---

## Exemplo Completo: Criar Livewire Component

```
SITUAÇÃO: Preciso criar um Livewire form com validação

PASSO 1: Resolver library ID
→ mcp_context7_resolve_library_id("Livewire", "livewire v4 form validation")

PASSO 2: Query docs
→ mcp_context7_query_docs(
     libraryId: "/websites/livewire_laravel_4_x",
     query: "form validation rule wire:model livewire v4"
   )

PASSO 3: Ler resultado
→ Entendi: Rules como array, mensagens em $this->validate()

PASSO 4: Implementar
→ Criar component com rules[] e validate()

PASSO 5: Se incompleto, refazer query com mais contexto
→ mcp_context7_query_docs(
     libraryId: "/websites/livewire_laravel_4_x",
     query: "error messages validation custom livewire v4"
   )
```

---

## Regras

1. **Version always**: Incluir versão na query (`v4`, `v12`, `v3`)
2. **Feature específico**: Query deve nomear a feature (`wire:model`, `form validation`)
3. **Se resultado vazio**: Tentar query com sinônimos
4. **Se resultado incompleto**: Refazer com mais contexto
5. **Nunca assumir**: Não assumir que API de v3 funciona em v4
6. **Max retries**: 3 tentativas por questão; se falhar todas, perguntar usuário

---

## Queries que NÃO Funcionam

```
❌ "livewire tutorial"              → genérico demais
❌ "how to use wire:model"           → sem versão
❌ "filament form"                   → sem versão e sem feature específica
❌ "tailwind center div"             → genérico, usar docs mesmo

✅ "wire:model debounce livewire v4"
✅ "form field currency filament v4"
✅ "tailwind v4 arbitrary values responsive"
```
