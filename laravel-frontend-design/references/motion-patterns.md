# Motion Patterns — Catálogo de Animações

Referência de animações e micro-interações para os kits Laravel.
Priorizar CSS-first; usar Alpine.js ou JS apenas quando necessário.

---

## 1. Easings Premium

```css
:root {
    /* Naturais */
    --ease-out-expo:   cubic-bezier(0.16, 1, 0.3, 1);
    --ease-out-quart:  cubic-bezier(0.25, 1, 0.5, 1);
    --ease-in-out:     cubic-bezier(0.4, 0, 0.2, 1);

    /* Spring (bounce sutil) */
    --ease-spring:     cubic-bezier(0.34, 1.56, 0.64, 1);
    --ease-bounce:     cubic-bezier(0.68, -0.55, 0.265, 1.55);

    /* Durations */
    --dur-instant: 100ms;
    --dur-fast:    150ms;
    --dur-normal:  250ms;
    --dur-slow:    400ms;
    --dur-slower:  600ms;
}
```

## 2. Entrance Animations

### Fade Up (staggered)
```css
@keyframes kit-fade-up {
    from { opacity: 0; transform: translateY(16px); }
    to   { opacity: 1; transform: translateY(0); }
}
.kit-fade-up {
    animation: kit-fade-up 0.5s var(--ease-out-expo) both;
}
/* Stagger via nth-child ou style="--delay: N" */
.kit-fade-up[style*="--delay"] {
    animation-delay: calc(var(--delay) * 80ms);
}
```

### Scale In
```css
@keyframes kit-scale-in {
    from { opacity: 0; transform: scale(0.95); }
    to   { opacity: 1; transform: scale(1); }
}
```

### Slide In (lateral)
```css
@keyframes kit-slide-in-right {
    from { opacity: 0; transform: translateX(20px); }
    to   { opacity: 1; transform: translateX(0); }
}
@keyframes kit-slide-in-left {
    from { opacity: 0; transform: translateX(-20px); }
    to   { opacity: 1; transform: translateX(0); }
}
```

## 3. Hover Effects

### Lift (cards, buttons)
```css
.kit-hover-lift {
    transition: transform var(--dur-normal) var(--ease-spring),
                box-shadow var(--dur-normal) ease;
}
.kit-hover-lift:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px -5px rgb(0 0 0 / 0.1);
}
.kit-hover-lift:active {
    transform: translateY(0);
}
```

### Glow (CTAs, primary buttons)
```css
.kit-hover-glow {
    transition: box-shadow var(--dur-normal) ease;
}
.kit-hover-glow:hover {
    box-shadow: 0 0 20px -5px var(--color-primary-500 / 0.4),
                0 4px 12px -2px rgb(0 0 0 / 0.1);
}
```

### Scale (icons, avatars)
```css
.kit-hover-scale {
    transition: transform var(--dur-fast) var(--ease-spring);
}
.kit-hover-scale:hover {
    transform: scale(1.05);
}
```

## 4. Alpine.js Interaction Patterns

### Scroll-triggered reveal
```html
<div x-data x-intersect.once="$el.classList.add('kit-fade-up')">
    <!-- content -->
</div>
```

### Counter animation (stats)
```html
<span x-data="{ count: 0, target: {{ $value }} }"
      x-intersect.once="
          let start = performance.now();
          let duration = 1500;
          let step = (ts) => {
              let progress = Math.min((ts - start) / duration, 1);
              let eased = 1 - Math.pow(1 - progress, 3);
              count = Math.round(target * eased);
              if (progress < 1) requestAnimationFrame(step);
          };
          requestAnimationFrame(step);
      "
      x-text="count.toLocaleString()">
</span>
```

### Smooth accordion
```html
<div x-data="{ open: false }">
    <button @click="open = !open">
        <span :class="open && 'rotate-180'" class="transition-transform duration-300">▼</span>
    </button>
    <div x-show="open"
         x-collapse
         x-cloak>
        <!-- content -->
    </div>
</div>
```

### Toast auto-dismiss
```html
<div x-data="{ show: true }"
     x-init="setTimeout(() => show = false, 5000)"
     x-show="show"
     x-transition:enter="transition ease-out duration-300"
     x-transition:enter-start="opacity-0 translate-x-4"
     x-transition:enter-end="opacity-100 translate-x-0"
     x-transition:leave="transition ease-in duration-200"
     x-transition:leave-start="opacity-100 translate-x-0"
     x-transition:leave-end="opacity-0 translate-x-4">
```

## 5. Scroll-Aware Navbar

```html
<nav x-data="{
    scrolled: false,
    init() {
        window.addEventListener('scroll', () => {
            this.scrolled = window.scrollY > 20;
        }, { passive: true });
    }
}"
    :class="scrolled
        ? 'bg-white/80 dark:bg-neutral-900/80 backdrop-blur-lg shadow-sm border-b border-neutral-200/50'
        : 'bg-transparent'"
    class="fixed top-0 inset-x-0 z-50 transition-all duration-300">
```

## 6. Accessibility — prefers-reduced-motion

SEMPRE incluir no CSS do kit:

```css
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
        scroll-behavior: auto !important;
    }
}
```

## 7. Performance Guidelines

- Animar APENAS `transform` e `opacity` (propriedades composited)
- Evitar animar `width`, `height`, `top`, `left`, `margin`, `padding`
- Usar `will-change` com parcimônia e apenas quando mensuravelmente necessário
- Preferir `x-intersect` do Alpine sobre Intersection Observer manual
- Usar `x-cloak` em todo conteúdo que usa `x-show`
- Debounce animações scroll-triggered para evitar layout thrashing
