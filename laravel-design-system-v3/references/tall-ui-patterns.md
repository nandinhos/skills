# TALL UI Patterns — Projeto de Referência (eventos-control)

> Padrões visuais e arquiteturais extraídos do projeto eventos-control.
> Use como referência ao gerar componentes TALL Stack.

---

## Paleta de Cores (X Wallet / eventos-control)

```css
@theme {
    --font-sans: 'Inter', ui-sans-serif, system-ui, sans-serif;

    /* Cores base */
    --color-primary: #B2F142;      /* lime neon — ação principal */
    --color-dark:    #0D0D0D;      /* quase preto — texto sobre primary */
    --color-light:   #F9F9F9;      /* fundo claro */
    --color-border-gray: #EFEFEF;  /* bordas e divisores */
    --color-dark-text:   #1a1a1a; /* texto principal */
    --color-sub-text:    #888888;  /* texto secundário */

    /* Brand & Semantic */
    --color-brand:          var(--color-primary);
    --color-brand-content:  var(--color-dark);
    --color-sidebar:        var(--color-dark);
    --color-sidebar-foreground: #888888;
    --color-sidebar-accent: #1F1F1F;

    /* Radius */
    --radius-2xl: 1rem;
    --radius-3xl: 1.5rem;
    --radius-4xl: 2rem;
    --radius-5xl: 32px;
}
```

---

## Utilitários CSS Customizados (@utility)

```css
@utility text-neon {
    color: var(--color-primary);
    text-shadow: 0 0 8px rgba(178, 241, 66, 0.6);
}

@utility neon-glow {
    box-shadow: 0 0 20px -5px rgba(178, 241, 66, 0.4);
}

@utility neon-border {
    border-color: var(--color-primary);
    box-shadow: 0 0 15px -3px rgba(178, 241, 66, 0.3);
}
```

---

## Convenções Visuais

### Bordas e Raios
- **Padrão para cards/containers**: `rounded-3xl` (1.5rem)
- **Botões**: `rounded-full`
- **Inputs**: `rounded-2xl`
- **Badges**: `rounded-lg`
- **Dropdowns/menus**: `rounded-2xl`

### Sombras
- Cards: `shadow-sm`
- Botão primary: `shadow-lg shadow-lime-200/50`
- Botão danger: `shadow-lg shadow-red-200/50`
- Modal: `shadow-2xl`

### Dark Mode
- Fundo principal: `dark:bg-zinc-950`
- Cards: `dark:bg-zinc-900`
- Bordas: `dark:border-zinc-800`
- Texto secundário: `dark:text-zinc-400`
- Dividers: `dark:divide-zinc-800`

### Transições
- Padrão: `transition` (150ms)
- Slide-over/modal: `transition ease-in-out duration-500`
- Botões: `transition hover:brightness-95`

### Blur / Glass
- Modal overlay: `backdrop-blur-sm`
- Header: `backdrop-blur-md`
- Table bg: `backdrop-blur-sm bg-zinc-900/40`

---

## Inventário de Componentes TALL UI

### tall-ui/button.blade.php
```
Props:
  - variant: 'primary' | 'secondary' | 'danger' | 'icon'
  - icon: string|null (Phosphor/Heroicon)

Variantes:
  primary:   bg-primary text-dark rounded-full shadow-lg shadow-lime-200/50
  secondary: bg-white border border-gray-200 rounded-full hover:bg-gray-50
  danger:    bg-red-500 text-white rounded-full shadow-lg shadow-red-200/50
  icon:      w-10 h-10 rounded-full border border-gray-200
```

### tall-ui/badge.blade.php
```
Props:
  - color: 'zinc'|'gray'|'brand'|'green'|'emerald-900'|'blue'|'orange'|'red'|'yellow'|'amber-300'|'purple'|'teal'
  - variant: 'flat'|'outline'|'glow'
  - size: 'xs'|'sm'|'md'

Padrão visual: uppercase tracking-wider rounded-lg ring-1
Tamanho md: px-2.5 py-1 text-xs
```

### tall-ui/card.blade.php
```
Props:
  - padding: string (padrão: 'p-6')

Visual: bg-white dark:bg-zinc-900 border border-zinc-200 dark:border-zinc-800 rounded-3xl shadow-sm
```

### tall-ui/stat-card.blade.php
```
Props:
  - label: string (obrigatório)
  - value: string (obrigatório)
  - description: string|null
  - trend: 'up'|'down'|null
  - trendValue: string|null
  - color: 'brand' (padrão)

Usa: <x-tall-ui.card> + <x-tall-ui.heading>
Trend: bg-green-100 text-green-700 (up) | bg-red-100 text-red-700 (down)
```

### tall-ui/heading.blade.php
```
Props:
  - size: 'xs'|'sm'|'md'|'lg'|'xl'

Visual: uppercase tracking-widest font-black text-zinc-900
```

### tall-ui/empty-state.blade.php
```
Slot: $slot (ações opcionais)
Visual: centralizado, ícone grande, título, descrição
```

### tall-ui/form/input.blade.php
```
Props:
  - disabled: bool
  - icon: string|null
  - suffix: string|null
  - prefix: string|null

Classes base: py-3 rounded-2xl border-gray-100 bg-white text-sm
Focus: border-primary focus:ring-4 focus:ring-primary/10
Dark: dark:border-white/10 dark:bg-white/5 dark:text-zinc-100
```

### tall-ui/form/select.blade.php
```
Herda padrão do input.
```

### tall-ui/form/label.blade.php
```
Visual: text-xs font-bold uppercase tracking-widest text-zinc-600
```

### tall-ui/form/error.blade.php
```
Visual: text-xs text-red-500 mt-1
```

### tall-ui/form/checkbox.blade.php
```
Visual: accent-primary rounded
```

### tall-ui/form/toggle.blade.php
```
Alpine.js toggle com animação, cores primary
```

### tall-ui/modal/index.blade.php
```
Props:
  - name: string (obrigatório)
  - show: bool (padrão: false)
  - maxWidth: 'xs'|'sm'|'md'|'lg'|'xl'|'2xl'|'3xl'|'4xl'|'5xl' (padrão: '2xl')

Events: @modal-show.window, @modal-close.window
Alpine: x-teleport="body", backdrop-blur-sm, rounded-3xl
```

### tall-ui/modal/confirm.blade.php
```
Props: name, title, message, confirmText, cancelText
Botão confirm: variant="danger"
Emite evento de confirmação
```

### tall-ui/slide-over.blade.php
```
Props:
  - name: string
  - maxWidth: 'sm'|'md'|'lg'|'xl'|'2xl' (padrão: 'md')
  - title: string|null

Desliza da direita, x-transition translate-x-full
bg-white dark:bg-zinc-950 border-l
```

### tall-ui/toast.blade.php
```
Alpine x-data com array de notifications
Event: @notify.window
Types: success (border-brand/40), error (border-red-500/40), info (border-blue-500/40)
Position: fixed top-4 right-4
Visual: dark — bg-zinc-900, texto branco, ícones coloridos
```

### tall-ui/table/index.blade.php
```
Slot: $headers (thead), $slot (tbody)
Visual: rounded-3xl border overflow-hidden
Header bg: bg-zinc-50/50 dark:bg-zinc-800/20
Backdrop blur
```

### tall-ui/table/header.blade.php
```
Props: sortable, sorted (bool), direction ('asc'|'desc')
Visual: text-xs font-semibold text-zinc-500 uppercase tracking-wide px-6 py-3
```

### tall-ui/table/row.blade.php
```
Visual: hover:bg-zinc-50 dark:hover:bg-zinc-800/50 transition-colors
```

### tall-ui/table/cell.blade.php
```
Visual: px-6 py-4 text-sm
```

### tall-ui/dropdown/index.blade.php
```
Alpine x-data show
Trigger via slot:trigger
bg-white dark:bg-zinc-900 rounded-2xl shadow-xl border border-zinc-200
```

### tall-ui/dropdown/item.blade.php
```
Visual: px-4 py-2 text-sm hover:bg-zinc-50 rounded-xl
```

### tall-ui/sidebar/group.blade.php
```
Props: title
Visual: section heading uppercase tracking-widest text-[10px] text-zinc-400
```

### tall-ui/sidebar/item.blade.php
```
Props: href, icon, active (bool)
Active: bg-sidebar-accent text-white
Hover: hover:bg-sidebar-accent/50
```

### tall-ui/sidebar/promo-card.blade.php
```
Card de destaque na sidebar com ação
Visual: bg-zinc-800 rounded-2xl p-4
```

### tall-ui/dashboard/header.blade.php
```
Slot: $title, ações
Border bottom border-zinc-200
```

### tall-ui/dashboard/action-row.blade.php
```
Row de ações com botões alinhados
flex items-center justify-between gap-3
```

---

## Layouts

### layouts/app.blade.php
```
Sidebar fixa (dark, --color-sidebar)
Content area: ml-{sidebar-width} flex-1
Header fixo opcional
```

### layouts/auth.blade.php
```
Centralizado, background light
Variantes: card, simple
```

---

## Padrão de Single-File Livewire (VOLT)

```blade
{{-- resources/views/components/{entidade}/⚡{action}.blade.php --}}
<?php
use function Livewire\Volt\{state, computed, action, on};

state(['search' => '', 'perPage' => 15]);

$items = computed(function () {
    return Model::query()
        ->when($this->search, fn($q) => $q->where('name', 'like', "%{$this->search}%"))
        ->paginate($this->perPage);
});

$delete = action(function (int $id) {
    abort_unless(auth()->user()->can('manage-contracts'), 403);
    Model::findOrFail($id)->delete();
    $this->dispatch('notify', type: 'success', message: 'Excluído!');
});
?>

<div>
    {{-- Search + filters --}}
    <div class="flex gap-3 mb-4">
        <x-tall-ui.form.input wire:model.live.debounce.300ms="search" placeholder="Buscar..." icon="magnifying-glass" />
    </div>

    {{-- Table --}}
    <x-tall-ui.table>
        <x-slot name="headers">
            <x-tall-ui.table.header>Nome</x-tall-ui.table.header>
        </x-slot>
        @forelse ($this->items as $item)
            <x-tall-ui.table.row>
                <x-tall-ui.table.cell>{{ $item->name }}</x-tall-ui.table.cell>
            </x-tall-ui.table.row>
        @empty
            <tr><td colspan="99"><x-tall-ui.empty-state title="Nenhum item" /></td></tr>
        @endforelse
    </x-tall-ui.table>

    {{-- Paginação --}}
    <div class="mt-4">{{ $this->items->links() }}</div>
</div>
```

---

## Padrão de Autorização (Gates)

```php
// AppServiceProvider.php
Gate::define('manage-contracts',  fn(User $u) => in_array($u->role->value, ['ADMIN', 'RECEIVABLES']));
Gate::define('manage-receivables', fn(User $u) => in_array($u->role->value, ['ADMIN', 'RECEIVABLES']));
Gate::define('manage-financial',   fn(User $u) => in_array($u->role->value, ['ADMIN', 'FINANCIAL']));
```

```blade
@can('manage-contracts')
    <x-button variant="danger" wire:click="delete({{ $item->id }})">Excluir</x-button>
@endcan
```

---

## Imports CSV Wizard

```
resources/views/components/imports/⚡wizard.blade.php
Props: type ('contracts'|'receivables'|'payables')
3 steps: upload → preview → confirmação
Gate: manage-contracts | manage-receivables | manage-financial
```

---

## Dispatch de Notificações

```php
// No componente Livewire
$this->dispatch('notify', type: 'success', message: 'Operação concluída!');
$this->dispatch('notify', type: 'error',   message: 'Algo deu errado.');
$this->dispatch('notify', type: 'info',    message: 'Informação importante.');

// Para abrir modal
$this->dispatch('modal-show', name: 'confirm-delete');

// Para fechar modal
$this->dispatch('modal-close', name: 'confirm-delete');
```

---

## Padrões de Categorização de Componentes

| Categoria | Componentes |
|-----------|------------|
| `actions` | button, icon-button, link |
| `forms` | input, select, textarea, checkbox, toggle, label, error |
| `feedback` | badge, toast, empty-state, spinner, skeleton, alert |
| `data` | table, table.header, table.row, table.cell, card, stat-card |
| `overlays` | modal, modal.confirm, slide-over |
| `navigation` | dropdown, breadcrumb, tabs, pagination |
| `layout` | sidebar, sidebar.item, sidebar.group, dashboard.header |
