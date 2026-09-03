# Template: Blade Component

> Genérico para qualquer projeto Laravel Blade. Adaptar ao design system do projeto após detect.

## Quando Usar

- UI element reutilizável em várias páginas
- Estático (ou com Alpine.js simples)
- Não precisa de estado do banco de dados
- Não precisa de `wire:` directives

## Estrutura de Arquivos

```
resources/views/components/
└── {module}/
    └── {component-name}.blade.php
```

## Template: Blade

```blade
{{-- resources/views/components/{module}/{component-name}.blade.php --}}
{{-- Adaptar classes ao design system do projeto --}}

@props([
    'title' => '',
    'subtitle' => '',
])

<div class="rounded-2xl border border-zinc-200 bg-white p-6 shadow-sm">
    {{-- Header --}}
    @if($title || $slot->isNotEmpty())
    <div class="mb-4">
        @if($title)
            <h3 class="font-bold text-zinc-900">{{ $title }}</h3>
        @endif
        @if($subtitle)
            <p class="text-sm text-zinc-500 mt-0.5">{{ $subtitle }}</p>
        @endif
    </div>
    @endif

    {{-- Content --}}
    {{ $slot }}
</div>
```

## Como Usar

```blade
<x-{module}.{component-name} title="Título" subtitle="Subtítulo">
    <p>Conteúdo interno</p>
</x-{module}.{component-name}>
```

## Regras

1. **Sempre usar `@props()`** com defaults
2. **Sempre usar design tokens do projeto** (não hardcoded)
3. **Sempre verificar balance de divs** antes de usar em Livewire
4. **Testar no browser** após criar

## Validação

```bash
# Verificar que não quebra Livewire
vendor/bin/sail artisan test --filter=BladeComponent

# Formatar
vendor/bin/sail bin pint --dirty
```
