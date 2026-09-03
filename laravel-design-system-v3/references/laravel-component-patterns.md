# Padrões de Componentes Laravel 12 + Livewire 4

Guia de referência para identificação, categorização e documentação
de componentes no ecossistema Laravel 12 / Livewire 4 / Tailwind / Alpine.js.

---

## 1. Anatomia de um Componente Blade

### Estrutura mínima detectável pelo scanner

```php
{{-- resources/views/components/forms/input.blade.php --}}
@props([
    'label'       => null,
    'error'       => null,
    'helper'      => null,
    'disabled'    => false,
    'required'    => false,
])

<div {{ $attributes->only(['class', 'wire:key']) }}>
    @if($label)
        <label class="block text-sm font-medium text-neutral-700 mb-1">
            {{ $label }}
            @if($required) <span class="text-error-default">*</span> @endif
        </label>
    @endif

    <input
        {{ $attributes->except(['class', 'label', 'error', 'helper']) }}
        @disabled($disabled)
        class="w-full rounded-md border px-3 py-2 text-sm
               @error('...') border-error-default @else border-neutral-300 @enderror
               focus:outline-none focus:ring-2 focus:ring-primary-500"
    >

    @if($error)
        <p class="mt-1 text-xs text-error-default">{{ $error }}</p>
    @endif

    @if($helper)
        <p class="mt-1 text-xs text-neutral-500">{{ $helper }}</p>
    @endif
</div>
```

### O que o scanner extrai do `@props()`:
- Nomes dos props e defaults
- Tipos inferidos pelos defaults (null → any, false → bool, [] → array)
- Props sem default → `required: true`

---

## 2. Anatomia de um Componente Livewire 4

### Classe PHP
```php
<?php
// app/Livewire/Components/DataTable.php

namespace App\Livewire\Components;

use Livewire\Component;
use Livewire\WithPagination;
use Livewire\Attributes\{Computed, On, Locked};

class DataTable extends Component
{
    use WithPagination;

    // Props públicas (passadas via :prop="valor")
    public array $headers = [];
    public string $model = '';

    // Estado reativo (wire:model)
    public string $search = '';
    public string $sortBy = 'id';
    public string $sortDir = 'asc';
    public int $perPage = 15;

    // Computeds
    #[Computed]
    public function rows() { ... }

    // Eventos escutados
    #[On('record-deleted')]
    public function refresh() { $this->resetPage(); }

    // Eventos emitidos
    public function selectRow($id)
    {
        $this->dispatch('row-selected', id: $id);
    }

    public function render()
    {
        return view('livewire.components.data-table');
    }
}
```

### O que o scanner extrai:
- Propriedades `public` → props + estado reativo
- `#[Computed]` → computeds documentados
- `#[On('event')]` → eventos escutados
- `$this->dispatch('event')` → eventos emitidos
- `use Trait` → funcionalidades (WithPagination, WithFileUploads, etc.)
- `#[Locked]` → props somente leitura

---

## 3. Categorização Automática de Componentes

### Regras de categorização por caminho de arquivo:

```python
CATEGORY_MAP = {
    "components/layout":     "layout",
    "components/forms":      "forms",
    "components/form":       "forms",
    "components/feedback":   "feedback",
    "components/alerts":     "feedback",
    "components/navigation": "navigation",
    "components/nav":        "navigation",
    "components/data":       "data",
    "components/tables":     "data",
    "components/actions":    "actions",
    "components/buttons":    "actions",
    "components/overlays":   "overlays",
    "components/modals":     "overlays",
    "components/media":      "media",
    "components/ui":         "INFER_BY_NAME",  # usar nome do componente
}

# Inferência por nome quando não há pasta de categoria
NAME_CATEGORY_MAP = {
    r"(sidebar|navbar|nav|header|footer|shell|page|section)": "layout",
    r"(input|select|textarea|checkbox|radio|switch|toggle|upload|form)": "forms",
    r"(alert|toast|badge|spinner|progress|skeleton|empty)": "feedback",
    r"(breadcrumb|tab|pagination|dropdown|menu|step)": "navigation",
    r"(table|card|list|stat|grid|row|column|cell)": "data",
    r"(button|btn|link|action|copy)": "actions",
    r"(modal|drawer|dialog|tooltip|popover|overlay)": "overlays",
    r"(avatar|image|icon|logo|media)": "media",
}
```

---

## 4. Padrões de Interação Alpine.js + Livewire 4

### 4.1 Modal controlado por Livewire
```html
<!-- Componente: x-overlays.modal -->
<div
    x-data="{ open: @entangle('showModal') }"
    x-show="open"
    x-transition:enter="transition ease-out duration-200"
    x-transition:enter-start="opacity-0 scale-95"
    x-transition:enter-end="opacity-100 scale-100"
>
    <!-- conteúdo -->
</div>
```

### 4.2 Busca com debounce
```html
<!-- Dentro de componente Livewire DataTable -->
<input
    type="search"
    wire:model.live.debounce.300ms="search"
    placeholder="Buscar..."
>
```

### 4.3 Dropdown Alpine puro
```html
<div x-data="{ open: false }" @click.outside="open = false">
    <button @click="open = !open">Opções</button>
    <div x-show="open" x-transition>
        <!-- itens -->
    </div>
</div>
```

### 4.4 Toast via eventos Livewire
```php
// No componente PHP:
$this->dispatch('toast', message: 'Salvo com sucesso!', type: 'success');
```
```html
<!-- No layout (escuta global): -->
<div
    x-data="{ toasts: [] }"
    @toast.window="toasts.push($event.detail); setTimeout(() => toasts.shift(), 3000)"
>
    <template x-for="toast in toasts" :key="toast.message">
        <div x-text="toast.message" :class="toast.type === 'error' ? 'bg-error-light' : 'bg-success-light'"></div>
    </template>
</div>
```

### 4.5 Confirmação antes de ação destrutiva
```html
<button
    wire:click="delete({{ $item->id }})"
    wire:confirm="Tem certeza? Esta ação não pode ser desfeita."
>
    Excluir
</button>
```

---

## 5. Estratégia de Merge do tailwind.config.js

### Algoritmo de merge seguro:

```javascript
// Regras:
// 1. theme.extend → SEMPRE merge profundo (nunca sobrescrever)
// 2. theme (raiz) → PRESERVAR existente, adicionar apenas chaves novas
// 3. plugins → UNION (deduplicar por nome de plugin)
// 4. content → UNION de arrays (deduplicar)
// 5. safelist → UNION

function mergeConfigs(existing, designSystem) {
    return {
        content: [...new Set([...existing.content, ...designSystem.content])],
        theme: {
            ...existing.theme,
            extend: deepMerge(
                existing.theme?.extend ?? {},
                designSystem.theme?.extend ?? {}
            )
        },
        plugins: deduplicatePlugins([
            ...(existing.plugins ?? []),
            ...(designSystem.plugins ?? [])
        ]),
        safelist: [...new Set([
            ...(existing.safelist ?? []),
            ...(designSystem.safelist ?? [])
        ])]
    }
}
```

### Conflitos de tokens (mesma chave, valores diferentes):
```
CONFLITO DETECTADO: colors.primary.500
  Existente: #3b82f6  (azul Tailwind padrão)
  Design System: #0ea5e9  (sky-500)

  Opções:
  [1] Usar valor do Design System (substitui)
  [2] Manter valor existente (ignora)
  [3] Renomear: ds-primary.500 (isola em namespace)
```

---

## 6. Registro de Componentes no AppServiceProvider

```php
// app/Providers/AppServiceProvider.php

public function boot(): void
{
    // Componentes do Design System
    Blade::componentNamespace('App\\View\\Components\\DesignSystem', 'ds');

    // Aliases explícitos (quando necessário)
    Blade::component('design-system.forms.input', 'input');
    Blade::component('design-system.feedback.alert', 'alert');
}
```

### Uso após registro:
```html
{{-- Com namespace --}}
<x-ds::forms.input label="Email" wire:model="email" />

{{-- Com alias --}}
<x-input label="Email" wire:model="email" />
```

---

## 7. Detecção de Dependências entre Componentes

O scanner detecta uso de componentes dentro de outros componentes:

```php
// Dentro de data-table.blade.php:
// <x-forms.input /> → depende de forms.input
// <x-actions.button /> → depende de actions.button
// <x-navigation.pagination /> → depende de navigation.pagination

DEPENDENCY_GRAPH = {
    "data.data-table": ["forms.input", "actions.button", "navigation.pagination"],
    "overlays.modal": ["actions.button"],
    "forms.form-group": ["forms.input", "forms.select", "forms.error-message"],
}
```

**Regra de instalação**: ao instalar um componente, instalar também suas dependências automaticamente.

---

## 8. Variantes de Componentes

### Padrão de variantes para buttons:
```html
{{-- variant: primary | secondary | ghost | danger | success | warning --}}
@props(['variant' => 'primary', 'size' => 'md', 'disabled' => false])

@php
$variantClasses = match($variant) {
    'primary'   => 'bg-primary-600 text-white hover:bg-primary-700 focus:ring-primary-500',
    'secondary' => 'bg-neutral-100 text-neutral-700 hover:bg-neutral-200 focus:ring-neutral-400',
    'ghost'     => 'bg-transparent text-neutral-600 hover:bg-neutral-100',
    'danger'    => 'bg-error-default text-white hover:bg-red-700 focus:ring-red-500',
    'success'   => 'bg-success-default text-white hover:bg-green-700',
    default     => 'bg-primary-600 text-white hover:bg-primary-700',
};

$sizeClasses = match($size) {
    'xs' => 'px-2 py-1 text-xs',
    'sm' => 'px-3 py-1.5 text-sm',
    'md' => 'px-4 py-2 text-sm',
    'lg' => 'px-5 py-2.5 text-base',
    'xl' => 'px-6 py-3 text-base',
    default => 'px-4 py-2 text-sm',
};
@endphp
```

O scanner detecta automaticamente variantes via `match()` e `@if` condicionais.
