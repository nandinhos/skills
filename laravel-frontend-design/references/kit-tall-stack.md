# Kit TALL Stack — Referência Completa de Geração

Este arquivo contém os padrões detalhados para gerar componentes TALL Stack
(Blade + Livewire v4 + Alpine.js + Tailwind CSS v4) a partir do DNA visual extraído.

---

## 1. Estrutura de Diretórios Gerada

```
design-system-tall/
├── design-system.json                 ← Manifesto (tokens + components + metadata)
├── design-system.md                   ← Documentação visual com exemplos
├── tailwind.config.js                 ← Extensões de tema (se Tailwind v3)
├── resources/
│   ├── css/
│   │   ├── app.css                    ← Tailwind v4 imports + @layer components
│   │   ├── design-tokens.css          ← CSS custom properties
│   │   └── kit-animations.css         ← @keyframes + motion utilities
│   ├── js/
│   │   └── kit-interactions.js        ← Alpine components globais (se necessário)
│   └── views/components/kit/          ← Prefixo "kit" para evitar conflitos
│       ├── layout/
│       ├── actions/
│       ├── forms/
│       ├── feedback/
│       ├── navigation/
│       ├── data/
│       ├── overlays/
│       ├── media/
│       └── marketing/
├── app/Livewire/Kit/                  ← Classes Livewire do kit
│   ├── DataTable.php
│   ├── FileUpload.php
│   ├── InfiniteScroll.php
│   └── SearchInput.php
├── app/View/Components/Kit/           ← Classes PHP para componentes complexos
│   └── AppShell.php
└── INSTALL-TALL.md                    ← Guia de instalação step-by-step
```

## 2. Prefixo de Componentes

Todos os componentes usam o prefixo `kit.` para evitar conflitos com componentes
existentes no projeto:

```blade
{{-- Uso --}}
<x-kit.button variant="primary">Save</x-kit.button>
<x-kit.card>Content</x-kit.card>
<x-kit.forms.input label="Email" wire:model="email" />
<livewire:kit.data-table :headers="$headers" :rows="$rows" />
```

## 3. Padrão de Componente Blade

### 3.1 Componente Puro Blade (sem estado)

```php
{{-- resources/views/components/kit/feedback/alert.blade.php --}}
@props([
    'variant' => 'info',       // info | success | warning | error
    'title' => null,
    'dismissible' => false,
    'icon' => true,
])
@php
$styles = match($variant) {
    'info'    => ['bg' => 'bg-blue-50 dark:bg-blue-950/50', 'border' => 'border-blue-200 dark:border-blue-800', 'text' => 'text-blue-800 dark:text-blue-200', 'icon' => 'heroicon-o-information-circle'],
    'success' => ['bg' => 'bg-emerald-50 dark:bg-emerald-950/50', 'border' => 'border-emerald-200 dark:border-emerald-800', 'text' => 'text-emerald-800 dark:text-emerald-200', 'icon' => 'heroicon-o-check-circle'],
    'warning' => ['bg' => 'bg-amber-50 dark:bg-amber-950/50', 'border' => 'border-amber-200 dark:border-amber-800', 'text' => 'text-amber-800 dark:text-amber-200', 'icon' => 'heroicon-o-exclamation-triangle'],
    'error'   => ['bg' => 'bg-red-50 dark:bg-red-950/50', 'border' => 'border-red-200 dark:border-red-800', 'text' => 'text-red-800 dark:text-red-200', 'icon' => 'heroicon-o-x-circle'],
};
@endphp

<div {{ $attributes->class([
    'kit-alert flex gap-3 rounded-xl border p-4',
    $styles['bg'], $styles['border'], $styles['text'],
]) }}
    @if($dismissible)
        x-data="{ open: true }"
        x-show="open"
        x-transition:leave="transition ease-in duration-200"
        x-transition:leave-start="opacity-100 scale-100"
        x-transition:leave-end="opacity-0 scale-95"
    @endif
    role="alert"
>
    @if($icon)
        <x-kit.icon :name="$styles['icon']" class="mt-0.5 size-5 shrink-0" />
    @endif
    <div class="flex-1 min-w-0">
        @if($title)
            <p class="font-semibold text-sm">{{ $title }}</p>
        @endif
        <div class="text-sm opacity-90">{{ $slot }}</div>
    </div>
    @if($dismissible)
        <button @click="open = false" class="shrink-0 opacity-60 hover:opacity-100 transition-opacity">
            <x-kit.icon name="heroicon-o-x-mark" class="size-4" />
        </button>
    @endif
</div>
```

### 3.2 Componente com Alpine.js (interativo)

```php
{{-- resources/views/components/kit/navigation/tabs.blade.php --}}
@props([
    'tabs' => [],              // ['label' => 'Tab 1', 'id' => 'tab1']
    'active' => null,
    'variant' => 'underline',  // underline | pills | enclosed
])
@php
$active = $active ?? ($tabs[0]['id'] ?? null);
@endphp

<div x-data="{
    activeTab: '{{ $active }}',
    indicatorStyle: {},
    updateIndicator() {
        const el = this.$refs[this.activeTab];
        if (el) {
            this.indicatorStyle = {
                width: el.offsetWidth + 'px',
                left: el.offsetLeft + 'px',
            };
        }
    }
}"
    x-init="$nextTick(() => updateIndicator())"
    {{ $attributes->class(['kit-tabs']) }}
>
    <div class="relative flex border-b border-neutral-200 dark:border-neutral-700">
        @foreach($tabs as $tab)
            <button
                x-ref="{{ $tab['id'] }}"
                @click="activeTab = '{{ $tab['id'] }}'; updateIndicator()"
                :class="activeTab === '{{ $tab['id'] }}'
                    ? 'text-primary-600 dark:text-primary-400'
                    : 'text-neutral-500 hover:text-neutral-700 dark:text-neutral-400'"
                class="px-4 py-2.5 text-sm font-medium transition-colors relative"
            >
                {{ $tab['label'] }}
            </button>
        @endforeach
        {{-- Sliding indicator --}}
        <div class="absolute bottom-0 h-0.5 bg-primary-600 dark:bg-primary-400 transition-all duration-300 ease-out"
             :style="indicatorStyle">
        </div>
    </div>

    <div class="mt-4">
        {{ $slot }}
    </div>
</div>
```

### 3.3 Componente Livewire v4

```php
<?php
// app/Livewire/Kit/DataTable.php
namespace App\Livewire\Kit;

use Livewire\Component;
use Livewire\WithPagination;
use Livewire\Attributes\Url;
use Livewire\Attributes\Computed;

class DataTable extends Component
{
    use WithPagination;

    #[Url]
    public string $search = '';

    #[Url]
    public string $sortBy = '';

    #[Url]
    public string $sortDir = 'asc';

    public array $headers = [];
    public string $model;
    public int $perPage = 15;

    public function sort(string $column): void
    {
        if ($this->sortBy === $column) {
            $this->sortDir = $this->sortDir === 'asc' ? 'desc' : 'asc';
        } else {
            $this->sortBy = $column;
            $this->sortDir = 'asc';
        }
        $this->resetPage();
    }

    #[Computed]
    public function rows()
    {
        $query = app($this->model)->query();

        if ($this->search) {
            $searchableColumns = collect($this->headers)
                ->where('searchable', true)
                ->pluck('key');
            $query->where(function ($q) use ($searchableColumns) {
                foreach ($searchableColumns as $col) {
                    $q->orWhere($col, 'like', "%{$this->search}%");
                }
            });
        }

        if ($this->sortBy) {
            $query->orderBy($this->sortBy, $this->sortDir);
        }

        return $query->paginate($this->perPage);
    }

    public function render()
    {
        return view('livewire.kit.data-table');
    }
}
```

## 4. CSS Design Tokens (TALL Stack)

```css
/* resources/css/design-tokens.css */
:root {
    /* ── Cores (geradas do DNA) ── */
    --color-primary-50:  /* extraído */;
    --color-primary-100: /* extraído */;
    --color-primary-200: /* extraído */;
    --color-primary-300: /* extraído */;
    --color-primary-400: /* extraído */;
    --color-primary-500: /* extraído */;
    --color-primary-600: /* extraído */;
    --color-primary-700: /* extraído */;
    --color-primary-800: /* extraído */;
    --color-primary-900: /* extraído */;
    --color-primary-950: /* extraído */;

    /* Repetir para: secondary, neutral, accent */

    /* Semânticas */
    --color-success: /* extraído */;
    --color-warning: /* extraído */;
    --color-error:   /* extraído */;
    --color-info:    /* extraído */;

    /* Superfícies */
    --surface-bg:     /* extraído */;
    --surface-card:   /* extraído */;
    --surface-border: /* extraído */;
    --surface-input:  /* extraído */;

    /* ── Tipografia ── */
    --font-display: /* extraído */, ui-sans-serif, system-ui;
    --font-body:    /* extraído */, ui-sans-serif, system-ui;
    --font-mono:    /* extraído */, ui-monospace, monospace;

    /* ── Radius ── */
    --radius-sm:  0.25rem;
    --radius-md:  0.375rem;
    --radius-lg:  0.5rem;
    --radius-xl:  0.75rem;
    --radius-2xl: 1rem;
    --radius-3xl: 1.5rem;
    --radius-full: 9999px;

    /* ── Shadows ── */
    --shadow-sm:   0 1px 2px 0 rgb(0 0 0 / 0.05);
    --shadow-md:   0 4px 6px -1px rgb(0 0 0 / 0.1);
    --shadow-lg:   0 10px 15px -3px rgb(0 0 0 / 0.1);
    --shadow-xl:   0 20px 25px -5px rgb(0 0 0 / 0.1);
    --shadow-glow: 0 0 20px -5px var(--color-primary-500 / 0.3);

    /* ── Transitions ── */
    --ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1);
    --ease-spring:   cubic-bezier(0.34, 1.56, 0.64, 1);
    --duration-fast:   150ms;
    --duration-normal: 250ms;
    --duration-slow:   400ms;
}

/* Dark mode tokens */
.dark {
    --surface-bg:     /* dark value */;
    --surface-card:   /* dark value */;
    --surface-border: /* dark value */;
    --surface-input:  /* dark value */;
}
```

## 5. Tailwind v4 app.css

```css
/* resources/css/app.css */
@import 'tailwindcss';
@import './design-tokens.css';
@import './kit-animations.css';

/* ── Custom theme extensions via @theme ── */
@theme {
    --color-primary-50:  var(--color-primary-50);
    --color-primary-500: var(--color-primary-500);
    --color-primary-600: var(--color-primary-600);
    --color-primary-700: var(--color-primary-700);

    --font-family-display: var(--font-display);
    --font-family-body:    var(--font-body);
    --font-family-mono:    var(--font-mono);

    --radius-xl:  var(--radius-xl);
    --radius-2xl: var(--radius-2xl);
}

/* ── Component layer ── */
@layer components {
    .kit-container {
        @apply mx-auto w-full max-w-7xl px-4 sm:px-6 lg:px-8;
    }
    .kit-prose {
        @apply max-w-none text-neutral-700 dark:text-neutral-300;
    }
}
```

## 6. Guia de Instalação (INSTALL-TALL.md)

O guia de instalação gerado deve incluir:

1. **Pré-requisitos**: Laravel 12+, Livewire v4, Tailwind CSS v4, Alpine.js 3.x
2. **Copiar arquivos**: componentes Blade → `resources/views/components/kit/`
3. **Copiar classes**: Livewire → `app/Livewire/Kit/`, View Components → `app/View/Components/Kit/`
4. **Merge CSS**: imports em `app.css`, tokens, animations
5. **Fontes**: adicionar links de fontes no layout (Google Fonts ou CDN)
6. **Ícones**: confirmar que `blade-heroicons` está instalado
7. **Build**: `npm run build && php artisan view:clear`
8. **Verificação**: checklist de componentes para testar

## 7. Componentes de Marketing (Landing Pages)

Os componentes de marketing são o diferencial premium do Kit TALL Stack.
Cada um deve ter:

- **Hero section**: com background gradient/imagem, heading com gradiente de texto,
  subtítulo, CTA buttons, e opcionalmente uma ilustração ou mockup
- **Feature grid**: ícones ou ilustrações, heading, texto, layout assimétrico
- **Pricing table**: cards com destaque no plano recomendado, toggle mensal/anual
- **Testimonials**: com avatar, quote, nome, cargo, empresa, rating stars
- **FAQ accordion**: Alpine.js accordion com animação smooth de height
- **CTA section**: background com gradiente, texto grande, botão com glow effect
- **Stats section**: números grandes com animação de contagem (Alpine)
- **Logo cloud**: grid de logos de parceiros/clientes com grayscale hover color
- **Newsletter**: input + botão inline com sucesso animado

Cada componente de marketing aceita props para customização e usa os tokens
do design system para manter consistência visual.
