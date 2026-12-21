# Template — Guia de Uso (`usage-guide.md`)

Estrutura de referência para geração de `docs/design-system/usage-guide.md` (movida da Seção 12 de `SKILL.md`).

```markdown
# Guia de Uso — Design System TALL Stack

## Instalação em novo projeto

```bash
# Copiar componentes
cp -r docs/design-system/components/* resources/views/components/

# Adicionar tokens ao CSS
cat docs/design-system/design-tokens.css >> resources/css/app.css

# Build
npm run build && php artisan view:clear
```

## Convenções de nomenclatura

- Componentes Blade: `kebab-case` — `<x-stat-card>`, `<x-tall-ui.badge>`
- Subcomponentes: `<x-tall-ui.table.header>`, `<x-tall-ui.modal.confirm>`
- Livewire VOLT: prefixo `⚡` no arquivo — `⚡index.blade.php`
- Props booleanas: sem valor = true — `<x-button disabled />`

## Os 5 padrões mais comuns

### 1. Modal com formulário Livewire
```blade
<x-tall-ui.modal name="create-form" wire:model="showCreateModal">
    <form wire:submit="save">
        <x-tall-ui.form.input wire:model="name" placeholder="Nome" />
        <x-button type="submit">Salvar</x-button>
    </form>
</x-tall-ui.modal>
```

### 2. Toast notification
```blade
{{-- Livewire action: --}}
$this->dispatch('notify', type: 'success', message: 'Salvo com sucesso!');

{{-- No layout (uma vez apenas): --}}
<x-tall-ui.toast />
```

### 3. Tabela com badges de status
```blade
<x-tall-ui.table>
    <x-slot name="headers">
        <x-tall-ui.table.header>Nome</x-tall-ui.table.header>
        <x-tall-ui.table.header>Status</x-tall-ui.table.header>
    </x-slot>
    @foreach($items as $item)
        <x-tall-ui.table.row>
            <x-tall-ui.table.cell>{{ $item->name }}</x-tall-ui.table.cell>
            <x-tall-ui.table.cell>
                <x-badge color="{{ $item->isActive() ? 'green' : 'red' }}">
                    {{ $item->status }}
                </x-badge>
            </x-tall-ui.table.cell>
        </x-tall-ui.table.row>
    @endforeach
</x-tall-ui.table>
```

### 4. Stat cards de dashboard
```blade
<div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
    <x-tall-ui.stat-card label="Total" value="R$ 42.000" trend="up" trendValue="12%" />
    <x-tall-ui.stat-card label="Pendente" value="R$ 8.500" trend="down" trendValue="3%" />
    <x-tall-ui.stat-card label="Contratos" value="27" />
</div>
```

### 5. Empty state
```blade
<x-tall-ui.empty-state
    title="Nenhum resultado"
    description="Tente ajustar os filtros de busca."
    icon="magnifying-glass">
    <x-button variant="secondary">Limpar filtros</x-button>
</x-tall-ui.empty-state>
```

## Autorização com Gates
```php
// AppServiceProvider.php
Gate::define('manage-contracts', fn(User $u) => in_array($u->role, ['ADMIN', 'RECEIVABLES']));
```

```blade
@can('manage-contracts')
    <x-button variant="danger" wire:click="delete">Excluir</x-button>
@endcan
```
```
