# Template: Livewire Component

> Genérico para qualquer projeto com Livewire. Verificar versão (v3 vs v4) antes de aplicar.

## Quando Usar

- Precisa de estado do banco de dados
- Formulário com validação server-side
- Ações com persistência
- Testável com `Livewire::test()`

## Estrutura de Arquivos

```
app/Livewire/
└── {Module}/
    └── {ComponentName}.php

resources/views/livewire/
└── {module}/
    └── {component-name}.blade.php
```

## Template: Classe PHP

```php
<?php

namespace App\Livewire\{Module};

use Livewire\Component;
use Illuminate\View\View;

class {ComponentName} extends Component
{
    // ─── Properties ────────────────────────────────────────
    
    public ?string $name = null;

    // ─── Validation ─────────────────────────────────────────

    protected function rules(): array
    {
        return [
            'name' => ['required', 'string', 'max:255'],
        ];
    }

    // ─── Actions ────────────────────────────────────────────

    public function save(): void
    {
        $this->validate();

        // TODO: Implementar lógica

        $this->dispatch('close-modal');
    }

    // ─── Rendering ──────────────────────────────────────────

    public function render(): View
    {
        return view('livewire.{module}.{component-name}');
    }
}
```

## Template: Blade View

```blade
{{-- resources/views/livewire/{module}/{component-name}.blade.php --}}
{{-- ⚠️ EXATAMENTE 1 root element (Livewire v4 requirement) --}}

<div>
    <form wire:submit="save" class="space-y-6">
        {{-- Campo --}}
        <div>
            <label for="name" class="block text-sm font-medium text-zinc-700 mb-1.5">
                Nome
            </label>
            <input
                type="text"
                id="name"
                wire:model="name"
                class="w-full rounded-xl border-zinc-200 bg-white px-4 py-2.5
                       text-zinc-900 placeholder-zinc-400
                       focus:border-primary focus:ring-2 focus:ring-primary/20
                       transition-colors"
                placeholder="Digite o nome"
            />
            @error('name')
                <p class="mt-1 text-xs text-red-500">{{ $message }}</p>
            @enderror
        </div>

        {{-- Botões --}}
        <div class="flex items-center justify-end gap-3 pt-4 border-t border-zinc-100">
            <button
                type="button"
                @click="$dispatch('close-modal')"
                class="px-4 py-2 text-sm font-medium text-zinc-500
                       hover:text-zinc-700 transition-colors"
            >
                Cancelar
            </button>
            <button
                type="submit"
                wire:loading.attr="disabled"
                class="px-6 py-2 bg-primary text-dark rounded-xl font-medium
                       hover:opacity-90 transition-opacity disabled:opacity-50"
            >
                <span wire:loading.remove>Salvar</span>
                <span wire:loading>Salvando...</span>
            </button>
        </div>
    </form>
</div>
```

## Regras CRÍTICAS (Livewire v4)

### 1. EXATAMENTE 1 Root Element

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

### 2. wire:model → prop existe

```php
public string $name = ''; // ← precisa existir
```

### 3. $dispatch (Alpine) vs Livewire.dispatch

```blade
{{-- Alpine.js (no mesmo blade) — CORRETO --}}
<button @click="$dispatch('modal-close', { name: 'create' })">

{{-- Livewire (para components diferentes) --}}
Livewire.dispatch('refresh-list')
```

### 4. Slots precisam de Layout

```php
// Se o blade usa {{ $slot }}:
#[Livewire\Attributes\Layout('layouts.app')]
```

## Context7 Queries

Antes de usar features específicas:
```
query: "wire:model livewire v4 debounce"
query: "#[Livewire\Attributes\On] listener v4"
query: "Livewire form validation rule v4"
```

## Validação

```bash
# Testar component
vendor/bin/sail artisan test --filter={ComponentName}

# Limpar cache Livewire
rm -rf storage/framework/views/livewire/

# Formatar
vendor/bin/sail bin pint --dirty
```
