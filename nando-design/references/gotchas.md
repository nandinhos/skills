# Gotchas — Laravel TALL Stack

> Armadilhas conhecidas ao trabalhar com Livewire v4, Filament v4, Alpine.js, Tailwind v4, Laravel v12. Atualize conforme descobrir novos problemas.

## Livewire v4

### ❌ MultipleRootElementsDetectedException

**Sintoma**: Erro 500, stack trace aponta para `SupportMultipleRootElementDetection.php`.

**Causa**: Livewire v4 valida HTML via `DOMDocument::loadHTML()`. Qualquer `</div>` excedente fecha tags prematuramente.

**Solução**: Garantir **EXATAMENTE 1 root element** no blade.

```bash
# Detectar divs desbalanceadas
python3 -c "
import re
with open('arquivo.blade.php') as f:
    content = f.read()
php_end = content.rfind('?>')
template = content[php_end:]
opens = len(re.findall(r'<div\s', template)) + len(re.findall(r'<div>', template))
closes = len(re.findall(r'</div>', template))
print(f'opens={opens}, closes={closes}, diff={opens-closes}')
"
```

### ❌ wire:model com props inexistentes

**Sintoma**: Warnings no console do browser.

**Causa**: Reuso de blade sem a prop correspondente no PHP.

**Solução**: Remover `wire:model` que referencia props inexistentes, ou adicionar a prop na classe.

### ❌ \$dispatch vs $dispatch

**Sintoma**: `SyntaxError: Invalid or unexpected token` no Alpine.

**Causa**: No Blade, `\$dispatch` escapa o `$`. Deve ser `$dispatch` puro.

```blade
{{-- ❌ Errado --}}
<button \$dispatch='modal-show'>

{{-- ✅ Correto --}}
<button @click="$dispatch('modal-show')">
```

### ❌ Livewire dispatch vs Alpine $dispatch

```blade
{{-- Alpine.js --}}
$dispatch('modal-show', { name: 'create' })

{{-- Livewire (para components) --}}
Livewire.dispatch('open-modal', { name: 'create' })
```

### ❌ Slot em component sem Layout attribute

**Sintoma**: `Call to undefined method on null`.

**Causa**: Component usa `{{ $slot }}` mas não tem `#[Livewire\Attributes\Layout]`.

**Solução**: Adicionar `#[Livewire\Attributes\Layout('layouts.app')]` na classe PHP.

### ❌ Cache de container após mudanças em blade

**Sintoma**: Alteração no blade não reflete nos testes.

**Solução**: `rm -rf storage/framework/views/livewire/`

---

## Alpine.js

### ❌ x-show sem re-avaliação após Livewire update

**Sintoma**: Modal abre no primeiro click, depois não.

**Solução**: Usar `@entangle` para bind bidirecional:
```blade
<div x-data="{ open: @entangle('isOpen') }">
```

### ❌ @click com variável não reativa

**Sintoma**: Click handler não funciona, sem erro no console.

**Solução**: Verificar que `x-data` está no elemento ou parent.

---

## Filament v4

### ❌ Form field API mudou de v3

**Sintoma**: `Form::make()` não funciona como em tutoriais de v3.

**Solução**: **Sempre consultar Context7** antes de usar forms Filament.

### ❌ Resource routes conflitando com Livewire

**Solução**: Verificar rotas com `php artisan route:list` para evitar conflito.

---

## Laravel v12

### ❌ Config não recarrega em runtime

**Solução**: `php artisan config:clear`

### ❌ Migration rollback não funciona em Sail

**Solução**: `vendor/bin/sail artisan migrate:fresh --seed`

---

## Tailwind CSS v4

### ❌ @apply com custom utilities

**Sintoma**: `@apply text-neon` não funciona.

**Solução**: Usar classe diretamente, não via `@apply`.

### ❌ Custom utilities não existem

**Sintoma**: `text-neon` não funciona.

**Causa**: `text-neon` é `@utility text-neon` definido no CSS — não é classe nativa do Tailwind.

**Solução**: Verificar que `@import "tailwindcss"` está no app.css e `@utility` está definido.

---

## Testing

### ❌ Test falha mas código funciona

1. Limpar cache: `rm -rf storage/framework/views/livewire/`
2. Hard refresh: `Ctrl+Shift+R`
3. Session antiga: `vendor/bin/sail artisan session:clear`

### ❌ Playwright não encontra elemento

**Causa**: Elemento dentro de `<iframe>` ou Shadow DOM.

**Solução**: `page.frameLocator()` para iframe.

---

## Debugging Checklist

Quando algo quebra sem explicação:

```
1. rm -rf storage/framework/views/livewire/
2. vendor/bin/sail artisan view:clear
3. vendor/bin/sail artisan config:clear
4. Ctrl+Shift+R (browser)
5. Verificar balance de divs
6. vendor/bin/sail artisan test --filter=NomeDoTest
7. Verificar browser console
```

---

## Adicionando Novos Gotchas

Quando descobrir uma nova armadilha:

1. Adicionar neste arquivo com o formato:
   ```
   ### ❌ Nome do Problema
   **Sintoma**: ...
   **Causa**: ...
   **Solução**: ...
   ```
2. Atualizar a skill com `skill_manage(action='patch', ...)`
