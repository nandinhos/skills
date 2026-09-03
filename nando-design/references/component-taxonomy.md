# Component Taxonomy

> Quando usar Blade Component vs Livewire Component vs Filament Resource.

## Resumo Rápido

| Tipo | Reativo | Estado no DB | Slot | Testável |
|------|---------|-------------|------|----------|
| **Blade Component** | ❌ (só Alpine) | ❌ | ✅ | Limitado |
| **Livewire Component** | ✅ | ✅ | ✅ | ✅ (Livewire::test) |
| **Filament Resource** | ✅ | ✅ | ❌ | ✅ (Pest) |

## Decision Tree

```
O componente precisa de estado do banco de dados?
├── NÃO → Blade Component (com Alpine.js se precisar de reatividade)
└── SIM → O projeto usa Livewire ou Filament?
    ├── Livewire → Livewire Component
    └── Filament → Filament Resource
```

## Blade Component

### Quando Usar

- UI element reutilizável em várias páginas
- Estático (sem dados do banco mudando em tempo real)
- Composável com Alpine.js para reatividade simples
- Slots para conteúdo flexible

### Estrutura de Arquivos

```
resources/views/components/
└── contracts/
    └── contract-card.blade.php

app/View/Components/
└── Contracts/
    └── ContractCard.php  (se class-based)
```

### Exemplo: Classe PHP

```php
<?php

namespace App\View\Components\Contracts;

use Illuminate\View\Component;
use Illuminate\View\View;

class ContractCard extends Component
{
    public function __construct(
        public ?\App\Models\Contract $contract = null,
        public bool $compact = false,
    ) {}

    public function render(): View
    {
        return view('components.contracts.contract-card');
    }
}
```

### Exemplo: Blade

```blade
{{-- resources/views/components/contracts/contract-card.blade.php --}}
@props(['contract' => null, 'compact' => false])

@if($contract)
<div class="rounded-2xl border border-zinc-200 bg-white p-6">
    <h3 class="font-bold">{{ $contract->artist?->name ?? '—' }}</h3>
    @unless($compact)
        <p class="text-sm text-zinc-500">{{ $contract->venue }}</p>
    @endunless
    {{ $slot }}
</div>
@endif
```

### Uso

```blade
<x-contracts.contract-card :contract="$contract" />
<x-contracts.contract-card :contract="$contract" compact>
    <p class="text-xs text-zinc-400 mt-2">Updated: {{ $contract->updated_at->format('d/m/Y') }}</p>
</x-contracts.contract-card>
```

---

## Livewire Component

### Quando Usar

- Formulário com validação server-side
- Lista com ordenação/filtros/paginação
- Qualquer UI que precise de estado reativo do banco
- Modais/slide-overs com lógica de negócio

### Estrutura de Arquivos

```
app/Livewire/
└── Contracts/
    └── Create.php

resources/views/livewire/
└── contracts/
    └── create.blade.php
```

### Regras CRÍTICAS Livewire v4

#### 1. EXATAMENTE 1 Root Element

```blade
{{-- ✅ CORRETO --}}
<div>
    <input wire:model="name" />
    <button wire:click="save">Salvar</button>
</div>

{{-- ❌ ERRADO — múltiplos roots --}}
<input wire:model="name" />
<button wire:click="save">Salvar</button>
```

#### 2. wire:model → prop existe na classe PHP

```php
// ❌ Warning no console se prop não existir
public string $name = ''; // ← precisa existir
```

#### 3. $dispatch (Alpine) vs Livewire.dispatch

```blade
{{-- Alpine.js (mesmo blade) — CORRETO --}}
<button @click="$dispatch('modal-close', { name: 'create' })">Fechar</button>

{{-- Livewire (outro component) — para listeners --}}
Livewire.dispatch('refresh-list')
```

#### 4. Slots com Layout

```php
<?php
// Se o blade usa {{ $slot }}, a classe precisa de:
#[Livewire\Attributes\Layout('layouts.app')]
```

---

## Filament Resource

### Quando Usar

- CRUD admin completo (list + create + edit + delete)
- Tabelas com filtros, bulk actions, exports
- Dashboard widgets administrativos
- Formulários admin com validação complexa

### Estrutura de Arquivos

```
app/Filament/Resources/
└── ContractResource/
    ├── ContractResource.php
    └── Pages/
        ├── ListContracts.php
        ├── CreateContract.php
        └── EditContract.php
```

### Filament + Livewire Coexiste?

Sim. Filament para admin, Livewire para páginas customizadas de frontend/ux.

---

## Regras Universais

1. **Reutilizar primeiro**: Verificar se já existe component similar antes de criar novo
2. **Stack-approach**: Não usar Livewire se o projeto não tem Livewire no composer.json
3. **Testar sempre**: Após criar component, rodar `vendor/bin/sail artisan test --filter=Nome`
