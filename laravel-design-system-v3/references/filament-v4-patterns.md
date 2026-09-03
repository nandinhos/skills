# Padrões Filament v4 — Referência para Design System

Esta referência documenta tudo que a skill precisa saber sobre o Filament v4
para gerar temas, CSS hooks, PanelProviders e escanear projetos existentes.

---

## 1. Arquitetura de Temas no Filament v4

### 1.1 Como o Filament v4 consome CSS

O Filament v4 usa **Tailwind CSS v4** e carrega o tema via `viteTheme()` no PanelProvider:

```php
// app/Providers/Filament/AdminPanelProvider.php
->viteTheme('resources/css/filament-theme.css')
```

O arquivo CSS **deve** começar com os imports obrigatórios do Filament:

```css
/* SEMPRE na ordem: tailwind → filament/support → outros pacotes */
@import 'tailwindcss';
@import '../../vendor/filament/support/resources/css/index.css';

/* Adicionar apenas os pacotes instalados: */
@import '../../vendor/filament/actions/resources/css/index.css';
@import '../../vendor/filament/forms/resources/css/index.css';
@import '../../vendor/filament/schemas/resources/css/index.css';
@import '../../vendor/filament/tables/resources/css/index.css';
@import '../../vendor/filament/notifications/resources/css/index.css';
@import '../../vendor/filament/widgets/resources/css/index.css';
@import '../../vendor/filament/infolists/resources/css/index.css';

/* Dark mode — obrigatório no final dos imports */
@variant dark (&:where(.dark, .dark *));
```

### 1.2 Sistema de CSS hooks (.fi-*)

O Filament v4 expõe classes CSS semânticas para override visual.
**Estas são as únicas formas "aprovadas" de customizar o visual do painel.**

#### Estrutura global
| Hook CSS | Elemento |
|---|---|
| `.fi-sidebar` | Barra lateral de navegação |
| `.fi-sidebar-nav` | Container da navegação no sidebar |
| `.fi-sidebar-nav-item` | Item de navegação |
| `.fi-sidebar-nav-item-label` | Label do item de nav |
| `.fi-topbar` | Barra superior (navbar) |
| `.fi-logo` | Logo do painel |
| `.fi-user-menu` | Menu do usuário |
| `.fi-page` | Container da página atual |
| `.fi-header` | Header da página |
| `.fi-footer` | Footer (se houver) |

#### Componentes
| Hook CSS | Elemento |
|---|---|
| `.fi-btn` | Botão padrão |
| `.fi-btn-color-primary` | Botão cor primária |
| `.fi-btn-color-danger` | Botão cor danger |
| `.fi-btn-size-sm` | Botão tamanho SM |
| `.fi-btn-size-lg` | Botão tamanho LG |
| `.fi-section` | Seção/card agrupador |
| `.fi-section-header` | Header da seção |
| `.fi-section-content` | Conteúdo da seção |
| `.fi-card` | Card simples |
| `.fi-modal` | Container do modal |
| `.fi-modal-content` | Conteúdo do modal |
| `.fi-modal-header` | Header do modal |
| `.fi-modal-footer` | Footer do modal |
| `.fi-badge` | Badge/tag |
| `.fi-badge-color-success` | Badge verde |
| `.fi-badge-color-danger` | Badge vermelho |

#### Formulários e Schemas
| Hook CSS | Elemento |
|---|---|
| `.fi-fo-field-wrp` | Wrapper de campo de formulário |
| `.fi-fo-field-wrp-label` | Label do campo |
| `.fi-input` | Input de texto |
| `.fi-select-input` | Select |
| `.fi-checkbox-input` | Checkbox |
| `.fi-radio-input` | Radio button |
| `.fi-fo-helper-text` | Texto auxiliar |
| `.fi-fo-error-message` | Mensagem de erro |

#### Tabelas
| Hook CSS | Elemento |
|---|---|
| `.fi-table` | Container da tabela |
| `.fi-table-header-cell` | Célula do cabeçalho |
| `.fi-table-cell` | Célula de dados |
| `.fi-table-row` | Linha da tabela |
| `.fi-table-filters` | Container dos filtros |
| `.fi-table-search-field` | Campo de busca da tabela |

#### Notificações
| Hook CSS | Elemento |
|---|---|
| `.fi-notification` | Container da notificação |
| `.fi-notification-title` | Título |
| `.fi-notification-body` | Corpo |
| `.fi-notification-icon` | Ícone |

---

## 2. Configuração de Cores no PanelProvider

### 2.1 Usando Color::hex() (recomendado para design systems)

```php
use Filament\Panel;
use Filament\Support\Colors\Color;

public function panel(Panel $panel): Panel
{
    return $panel
        // Cor primária via hex — Filament gera a paleta automaticamente
        ->colors([
            'primary' => Color::hex('#0ea5e9'),
        ]);
}
```

### 2.2 Usando paleta Tailwind

```php
use Filament\Support\Colors\Color;

->colors([
    'primary' => Color::Sky,      // ou Color::Blue, Color::Indigo, etc.
    'danger'  => Color::Rose,
    'success' => Color::Emerald,
    'warning' => Color::Orange,
    'info'    => Color::Cyan,
])
```

### 2.3 Paletas disponíveis no Filament

`Color::Slate`, `Color::Gray`, `Color::Zinc`, `Color::Neutral`, `Color::Stone`,
`Color::Red`, `Color::Orange`, `Color::Amber`, `Color::Yellow`, `Color::Lime`,
`Color::Green`, `Color::Emerald`, `Color::Teal`, `Color::Cyan`, `Color::Sky`,
`Color::Blue`, `Color::Indigo`, `Color::Violet`, `Color::Purple`, `Color::Fuchsia`,
`Color::Pink`, `Color::Rose`

### 2.4 ThemeMode

```php
use Filament\Enums\ThemeMode;

->defaultThemeMode(ThemeMode::Light)    // força modo claro
->defaultThemeMode(ThemeMode::Dark)     // força modo escuro
->defaultThemeMode(ThemeMode::System)   // segue preferência do OS
```

---

## 3. Estrutura de Diretórios Filament v4

### 3.1 Estrutura padrão de um Resource

```
app/Filament/Resources/
└── Customers/
    ├── CustomerResource.php          ← classe principal
    ├── Pages/
    │   ├── ListCustomers.php
    │   ├── CreateCustomer.php
    │   └── EditCustomer.php
    ├── Schemas/
    │   └── CustomerForm.php          ← NOVO no v4 (antes era inline)
    └── Tables/
        └── CustomersTable.php        ← NOVO no v4 (antes era inline)
```

### 3.2 Exemplo de Resource v4

```php
// app/Filament/Resources/Customers/CustomerResource.php
namespace App\Filament\Resources\Customers;

use Filament\Resources\Resource;

class CustomerResource extends Resource
{
    protected static ?string $model = Customer::class;
    protected static ?string $navigationIcon = 'heroicon-o-users';
    protected static ?string $navigationGroup = 'CRM';
    protected static ?int    $navigationSort = 1;

    public static function getPages(): array
    {
        return [
            'index'  => Pages\ListCustomers::route('/'),
            'create' => Pages\CreateCustomer::route('/create'),
            'edit'   => Pages\EditCustomer::route('/{record}/edit'),
            // 'view' => Pages\ViewCustomer::route('/{record}'),
        ];
    }
}
```

### 3.3 Schema (Form) v4

```php
// app/Filament/Resources/Customers/Schemas/CustomerForm.php
namespace App\Filament\Resources\Customers\Schemas;

use Filament\Forms\Components\TextInput;
use Filament\Forms\Components\Select;
use Filament\Schemas\Schema;

class CustomerForm
{
    public static function make(Schema $schema): Schema
    {
        return $schema->components([
            TextInput::make('name')->required()->maxLength(255),
            TextInput::make('email')->email()->required(),
            Select::make('status')
                ->options(['active' => 'Ativo', 'inactive' => 'Inativo'])
                ->default('active'),
        ]);
    }
}
```

### 3.4 Table v4

```php
// app/Filament/Resources/Customers/Tables/CustomersTable.php
namespace App\Filament\Resources\Customers\Tables;

use Filament\Tables\Table;
use Filament\Tables\Columns\TextColumn;
use Filament\Tables\Columns\BadgeColumn;
use Filament\Tables\Filters\SelectFilter;
use Filament\Actions\EditAction;
use Filament\Actions\DeleteAction;

class CustomersTable
{
    public static function make(Table $table): Table
    {
        return $table
            ->columns([
                TextColumn::make('name')
                    ->searchable()->sortable(),
                TextColumn::make('email')
                    ->searchable(),
                BadgeColumn::make('status')
                    ->colors(['success' => 'active', 'danger' => 'inactive']),
                TextColumn::make('created_at')
                    ->dateTime('d/m/Y')->sortable(),
            ])
            ->filters([
                SelectFilter::make('status')
                    ->options(['active' => 'Ativo', 'inactive' => 'Inativo']),
            ])
            ->recordActions([
                EditAction::make(),
                DeleteAction::make(),
            ])
            ->striped();
    }
}
```

---

## 4. Widgets Filament v4

### 4.1 StatsOverview Widget

```php
namespace App\Filament\Widgets;

use Filament\Widgets\StatsOverviewWidget as BaseWidget;
use Filament\Widgets\StatsOverviewWidget\Stat;

class StatsOverview extends BaseWidget
{
    protected function getStats(): array
    {
        return [
            Stat::make('Total Clientes', Customer::count())
                ->description('+12% este mês')
                ->color('success')
                ->icon('heroicon-o-users'),
            Stat::make('Receita Mensal', 'R$ 48.2k')
                ->color('primary'),
        ];
    }
}
```

### 4.2 Chart Widget

```php
namespace App\Filament\Widgets;

use Filament\Widgets\ChartWidget;

class RevenueChart extends ChartWidget
{
    protected static ?string $heading = 'Receita Mensal';

    protected function getData(): array
    {
        return [
            'datasets' => [
                ['label' => 'Receita', 'data' => [/* dados */]],
            ],
            'labels' => ['Jan', 'Fev', 'Mar', ...],
        ];
    }

    protected function getType(): string
    {
        return 'line'; // line | bar | pie | doughnut
    }
}
```

---

## 5. Render Hooks Disponíveis

Para injetar conteúdo Blade em pontos específicos do painel:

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

---

## 6. Mapeamento Design System → Filament v4

### 6.1 Tokens de cor → CSS variables → PanelProvider

```
Stitch color "Brand/Primary/500" → #0ea5e9
↓
design-tokens.css:  --color-primary-500: #0ea5e9;
↓
filament-theme.css: :root { --primary-500: var(--color-primary-500); }
↓
PanelProvider:      ->colors(['primary' => Color::hex('#0ea5e9')])
                    OU via CSS variable (override .fi-* classes)
```

### 6.2 Componentes Stitch → Componentes Filament

| Tela Stitch detectada | Componente Filament gerado |
|---|---|
| Tabela de dados com CRUD | `Resource` completo (Table + Schema) |
| Card com métricas/stats | `StatsOverviewWidget` |
| Gráfico de linha/barra | `ChartWidget` |
| Formulário de edição | `Schema` (CustomerForm, etc.) |
| Lista com filtros/busca | `Table` com `SelectFilter` + `SearchFilter` |
| Modal de confirmação | `DeleteAction` com `requiresConfirmation()` |
| Badge de status | `BadgeColumn` com `->colors()` |
| Sidebar com navegação | `navigationGroup`, `navigationIcon`, `navigationSort` |
| Dashboard overview | `Page` customizada + Widgets |

### 6.3 Classes Tailwind → CSS Hooks Filament

Quando o Stitch usa classes Tailwind nas telas, mapear para hooks Filament:

| Classe Tailwind no Stitch | Hook Filament equivalente |
|---|---|
| `.sidebar`, `w-64` fixo | `.fi-sidebar` |
| `.navbar`, `fixed top` | `.fi-topbar` |
| `.card`, `.rounded-xl.border` | `.fi-section` ou `.fi-card` |
| `<button class="...primary...">` | `.fi-btn.fi-btn-color-primary` |
| `<input type="text">` | `.fi-input` |
| `<table>`, `<thead>`, `<tr>` | `.fi-table`, `.fi-table-header-cell`, `.fi-table-row` |
| `.badge`, `.rounded-full.text-xs` | `.fi-badge` |
| Modal com `role="dialog"` | `.fi-modal` |

---

## 7. Comandos Artisan Filament v4

```bash
# Instalar Filament Panel Builder
composer require filament/filament:"^4.0"
php artisan filament:install --panels

# Criar novo painel
php artisan make:filament-panel admin

# Criar Resource
php artisan make:filament-resource Customer
php artisan make:filament-resource Customer --simple   # com modal CRUD
php artisan make:filament-resource Customer --soft-deletes

# Criar Page
php artisan make:filament-page Settings

# Criar Widget
php artisan make:filament-widget StatsOverview

# Criar usuário admin
php artisan make:filament-user

# Publicar assets após mudanças
php artisan filament:assets

# Otimizar para produção
php artisan filament:optimize

# Upgrade v3 → v4
php artisan filament:upgrade-directory-structure-to-v4 --dry-run
php artisan filament:upgrade-directory-structure-to-v4
```

---

## 8. vite.config.js para Filament v4

```js
// vite.config.js
import { defineConfig } from 'vite'
import laravel from 'laravel-vite-plugin'
import tailwindcss from '@tailwindcss/vite'

export default defineConfig({
    plugins: [
        tailwindcss(),
        laravel({
            input: [
                'resources/css/app.css',
                'resources/css/filament-theme.css',  // ← tema do painel
                'resources/js/app.js',
            ],
            refresh: true,
        }),
    ],
})
```

---

## 9. Detecção de Filament em projetos existentes

Para o `scan_filament.py`, verificar:

```python
# composer.json — pacotes instalados
filament_packages = [
    "filament/filament",
    "filament/tables",
    "filament/forms",
    "filament/schemas",
    "filament/actions",
    "filament/notifications",
    "filament/widgets",
    "filament/infolists",
]

# Estrutura de diretórios
filament_dirs = [
    "app/Filament/Resources",
    "app/Filament/Pages",
    "app/Filament/Widgets",
    "app/Filament/Clusters",
    "app/Providers/Filament",
]

# PanelProvider — extrair: id, path, resources, pages, widgets
# Regex: ->id\(['\"]([^'\"]+)['\"]\)
# Regex: ->path\(['\"]([^'\"]+)['\"]\)

# CSS existente — verificar se já há viteTheme
# Regex: ->viteTheme\(['\"]([^'\"]+)['\"]\)
```

---

## 10. Diferenças críticas v3 → v4 para o design system

| Aspecto | Filament v3 | Filament v4 |
|---|---|---|
| Tailwind | v3 com `tailwind.config.js` | v4 com `@import 'tailwindcss'` |
| CSS tema | `->theme(asset(...))` | `->viteTheme('resources/css/...')` |
| Forms | `filament/forms` (separado) | `filament/schemas` (unificado) |
| Infolists | `filament/infolists` (separado) | `filament/schemas` (unificado) |
| Schema class | inline no Resource | arquivo separado em `Schemas/` |
| Table class | inline no Resource | arquivo separado em `Tables/` |
| Actions | `Tables\Actions\*` | `Filament\Actions\*` (unificado) |
| Dark mode | `->darkMode()` | `->defaultThemeMode(ThemeMode::Dark)` |
| Cores | `->colors(['primary' => [...]])` | `->colors(['primary' => Color::Sky])` |
