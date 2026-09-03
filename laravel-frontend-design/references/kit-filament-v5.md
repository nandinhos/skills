# Kit Filament v5 — Referência Completa de Geração

Filament v5 = Filament v4 + Livewire v4. Sem mudanças de API.
Mesmos CSS hooks, mesma arquitetura de temas, mesmos padrões de Resources/Schemas/Tables.
A diferença é que agora Livewire v4 habilita reactive properties, lazy loading nativo,
e performance improvements que afetam como custom components são escritos.

---

## 1. Fatos Críticos

- **Filament v5** lançado em 16 Jan 2026, versão atual v5.5.0
- **Requer**: PHP 8.2+, Laravel 11/12, Livewire v4, Tailwind CSS v4
- **Tema via**: `->viteTheme('resources/css/filament-theme.css')` no PanelProvider
- **CSS hooks**: classes `.fi-*` são a única forma aprovada de customizar o visual
- **NÃO gerar** componentes `x-*` Blade para o interior do painel — usar CSS hooks e API PHP
- **Schemas** unificam Forms e Infolists (introduzido no v4, mantido no v5)
- **Tables** em arquivos separados em `Tables/` (introduzido no v4)
- **Filament Blueprint**: ferramenta premium de AI-assisted development (Laravel Boost extension)

## 2. Estrutura de Diretórios Gerada

```
design-system-filament/
├── design-system.json                 ← Manifesto completo
├── design-system.md                   ← Documentação visual
├── resources/css/
│   ├── filament-theme.css             ← Tema completo (importar via viteTheme)
│   └── filament-tokens.css            ← Tokens CSS custom properties
├── app/Providers/Filament/
│   └── <PanelId>PanelProvider.php     ← PanelProvider configurado
├── vite.config.js                     ← Exemplo com filament-theme.css
└── INSTALL-FILAMENT.md
```

## 3. Imports CSS Obrigatórios

```css
/* ORDEM OBRIGATÓRIA — nunca alterar */
@import 'tailwindcss';
@import '../../vendor/filament/support/resources/css/index.css';

/* Apenas pacotes instalados no composer.json: */
@import '../../vendor/filament/actions/resources/css/index.css';
@import '../../vendor/filament/forms/resources/css/index.css';
@import '../../vendor/filament/schemas/resources/css/index.css';
@import '../../vendor/filament/tables/resources/css/index.css';
@import '../../vendor/filament/notifications/resources/css/index.css';
@import '../../vendor/filament/widgets/resources/css/index.css';
@import '../../vendor/filament/infolists/resources/css/index.css';

/* Dark mode — SEMPRE no final dos imports */
@variant dark (&:where(.dark, .dark *));
```

## 4. Mapa Completo de CSS Hooks (.fi-*)

### Estrutura Global
| Hook | Elemento | Override Comum |
|---|---|---|
| `.fi-sidebar` | Barra lateral | background, border-right, width |
| `.fi-sidebar-nav` | Container nav | padding, gap |
| `.fi-sidebar-nav-item` | Item nav | border-radius, padding, color |
| `.fi-sidebar-nav-item-label` | Label do item | font-size, font-weight |
| `.fi-topbar` | Navbar superior | background, border-bottom, height |
| `.fi-logo` | Logo | max-height, width |
| `.fi-user-menu` | Menu usuário | - |
| `.fi-page` | Container página | padding, max-width |
| `.fi-header` | Header da página | margin-bottom |
| `.fi-footer` | Footer | - |

### Componentes
| Hook | Elemento | Override Comum |
|---|---|---|
| `.fi-btn` | Botão | border-radius, font-weight, transition |
| `.fi-btn-color-primary` | Botão primary | background, hover states |
| `.fi-btn-color-danger` | Botão danger | background |
| `.fi-btn-size-sm/lg` | Tamanhos | padding, font-size |
| `.fi-section` | Seção agrupadora | border-radius, border, shadow |
| `.fi-section-header` | Header seção | padding, border-bottom |
| `.fi-section-content` | Conteúdo | padding |
| `.fi-card` | Card | border-radius, shadow, border |
| `.fi-modal` | Modal container | - |
| `.fi-modal-content` | Conteúdo modal | border-radius, shadow |
| `.fi-modal-header/footer` | Header/Footer | padding |
| `.fi-badge` | Badge | border-radius, font-size |
| `.fi-badge-color-success/danger` | Badge colorido | background, color |

### Formulários & Schemas
| Hook | Elemento |
|---|---|
| `.fi-fo-field-wrp` | Wrapper campo |
| `.fi-fo-field-wrp-label` | Label |
| `.fi-input` | Input texto |
| `.fi-select-input` | Select |
| `.fi-checkbox-input` | Checkbox |
| `.fi-radio-input` | Radio |
| `.fi-fo-helper-text` | Texto auxiliar |
| `.fi-fo-error-message` | Erro |

### Tabelas
| Hook | Elemento |
|---|---|
| `.fi-table` | Container |
| `.fi-table-header-cell` | Cabeçalho |
| `.fi-table-cell` | Célula |
| `.fi-table-row` | Linha |
| `.fi-table-filters` | Filtros |
| `.fi-table-search-field` | Busca |

### Notificações
| Hook | Elemento |
|---|---|
| `.fi-notification` | Container |
| `.fi-notification-title` | Título |
| `.fi-notification-body` | Corpo |
| `.fi-notification-icon` | Ícone |

## 5. PanelProvider Premium Gerado

```php
<?php

namespace App\Providers\Filament;

use Filament\Panel;
use Filament\PanelProvider;
use Filament\Enums\ThemeMode;
use Filament\Support\Colors\Color;
use Filament\Navigation\NavigationGroup;

class AdminPanelProvider extends PanelProvider
{
    public function panel(Panel $panel): Panel
    {
        return $panel
            ->id('admin')
            ->path('admin')
            ->default()

            // ── Tema premium gerado do DNA visual ──
            ->viteTheme('resources/css/filament-theme.css')

            // ── Cores do design system ──
            ->colors([
                'primary' => Color::hex('/* extraído do DNA */'),
                'danger'  => Color::hex('/* extraído */'),
                'success' => Color::hex('/* extraído */'),
                'warning' => Color::hex('/* extraído */'),
                'info'    => Color::hex('/* extraído */'),
            ])

            // ── Dark mode ──
            ->defaultThemeMode(ThemeMode::System)

            // ── Tipografia (aplica fonte do design system) ──
            ->font('/* fonte do DNA */')

            // ── Login ──
            ->login()

            // ── Navegação ──
            ->navigationGroups([
                NavigationGroup::make('Dashboard')
                    ->icon('heroicon-o-home'),
                NavigationGroup::make('Content')
                    ->icon('heroicon-o-document-text'),
                NavigationGroup::make('Settings')
                    ->icon('heroicon-o-cog-6-tooth')
                    ->collapsed(),
            ])

            // ── Configurações visuais premium ──
            ->sidebarCollapsibleOnDesktop()
            ->sidebarWidth('18rem')
            ->maxContentWidth('full')
            ->databaseNotifications();
    }
}
```

## 6. Tokens CSS para Filament v5

```css
/* resources/css/filament-tokens.css */
:root {
    /* Paleta primary — gerada do DNA visual */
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

    /* Neutral */
    --color-neutral-50:  /* valor */;
    --color-neutral-100: /* valor */;
    --color-neutral-200: /* valor */;
    --color-neutral-300: /* valor */;
    --color-neutral-400: /* valor */;
    --color-neutral-500: /* valor */;
    --color-neutral-600: /* valor */;
    --color-neutral-700: /* valor */;
    --color-neutral-800: /* valor */;
    --color-neutral-900: /* valor */;
    --color-neutral-950: /* valor */;

    /* Tipografia */
    --font-family-sans: '/* fonte do DNA */', ui-sans-serif, system-ui;

    /* Radius base */
    --radius-sm:  0.25rem;
    --radius-md:  0.375rem;
    --radius-lg:  0.5rem;
    --radius-xl:  0.75rem;
    --radius-2xl: 1rem;

    /* Surfaces */
    --surface-sidebar:  var(--color-neutral-50);
    --surface-card:     #ffffff;
    --surface-border:   var(--color-neutral-200);
}

.dark {
    --surface-sidebar:  var(--color-neutral-950);
    --surface-card:     var(--color-neutral-900);
    --surface-border:   var(--color-neutral-800);
}
```

## 7. CSS Theme Premium — Overrides Completos

O tema gerado deve cobrir TODOS estes elementos com o DNA visual:

### 7.1 Sidebar
- Background com cor de superfície
- Nav items com border-radius e hover suave
- Active item com background primary + font-weight bold
- Transition em width para collapse/expand
- Logo area com padding adequado

### 7.2 Topbar
- Background com blur (glassmorphism sutil se o DNA pedir)
- Border-bottom sutil
- Altura consistente com o design

### 7.3 Cards & Sections
- Border-radius do design system
- Shadow layer progressiva (sm no rest, md no hover)
- Border sutil com cor neutral
- Dark mode com backgrounds apropriados

### 7.4 Botões
- Transition com easing spring para hover
- translateY(-1px) no hover para sensação de depth
- Active state com translateY(0)
- Focus-visible ring com cor primary

### 7.5 Tabelas
- Header cells com uppercase, letter-spacing, font-weight 600
- Row hover com background primary-50
- Striped alternation se o design pedir
- Transition suave no hover

### 7.6 Formulários
- Input focus com ring expansion animada
- Label com estilo consistente
- Error states com cor e ícone
- Helper text com opacity reduzida

### 7.7 Modais
- Backdrop com blur
- Content com border-radius 2xl
- Shadow dramatica (xl)
- Transition scale + opacity

### 7.8 Notifications
- Slide-in da direita
- Shadow suave
- Auto-dismiss com progress bar visual (se aplicável)

## 8. vite.config.js para Filament v5

```js
import { defineConfig } from 'vite'
import laravel from 'laravel-vite-plugin'
import tailwindcss from '@tailwindcss/vite'

export default defineConfig({
    plugins: [
        tailwindcss(),
        laravel({
            input: [
                'resources/css/app.css',
                'resources/css/filament-theme.css',
                'resources/js/app.js',
            ],
            refresh: true,
        }),
    ],
})
```

## 9. Render Hooks Disponíveis

```php
use Filament\View\PanelsRenderHook;

->renderHook(PanelsRenderHook::BODY_START,    fn() => ...)
->renderHook(PanelsRenderHook::BODY_END,      fn() => ...)
->renderHook(PanelsRenderHook::HEAD_START,    fn() => ...)
->renderHook(PanelsRenderHook::HEAD_END,      fn() => ...)
->renderHook(PanelsRenderHook::PAGE_START,    fn() => ...)
->renderHook(PanelsRenderHook::PAGE_END,      fn() => ...)
->renderHook(PanelsRenderHook::SIDEBAR_START, fn() => ...)
->renderHook(PanelsRenderHook::SIDEBAR_END,   fn() => ...)
->renderHook(PanelsRenderHook::TOPBAR_START,  fn() => ...)
->renderHook(PanelsRenderHook::TOPBAR_END,    fn() => ...)
```

Usar render hooks para injetar:
- Fontes Google via `HEAD_END`
- Scripts de analytics via `BODY_END`
- Banners ou notificações globais via `PAGE_START`
- Branding customizado via `SIDEBAR_START`

## 10. Artisan Commands Filament v5

```bash
# Instalar
composer require filament/filament:"^5.0"
php artisan filament:install --panels

# Gerar
php artisan make:filament-panel admin
php artisan make:filament-resource Customer
php artisan make:filament-page Settings
php artisan make:filament-widget StatsOverview
php artisan make:filament-user

# Pós-tema
php artisan filament:assets
php artisan view:clear
npm run build

# Produção
php artisan filament:optimize
```

## 11. Guia de Instalação (INSTALL-FILAMENT.md)

O guia deve incluir:

1. **Verificar Filament v5**: `composer show filament/filament` → v5.x
2. **Copiar CSS**: `filament-theme.css` e `filament-tokens.css` → `resources/css/`
3. **Atualizar vite.config.js**: adicionar `filament-theme.css` nos inputs
4. **Copiar/Atualizar PanelProvider**: merge com PanelProvider existente
5. **Fontes**: adicionar via render hook HEAD_END ou no layout Blade
6. **Build**: `npm run build && php artisan filament:assets && php artisan view:clear`
7. **Verificação**: acessar `/admin` e confirmar tema aplicado
