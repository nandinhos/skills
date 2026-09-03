# Template: Filament Resource

> Genérico para qualquer projeto com Filament. **Sempre consultar Context7 antes** — Filament v4 API mudou significativamente de v3.

## Quando Usar

- CRUD admin completo com list + create + edit + delete
- Tabelas com filtros, ordenação, bulk actions
- Dashboard widgets administrativos
- Formulários admin com validação complexa

## Estrutura de Arquivos

```
app/Filament/Resources/
└── {Model}Resource/
    ├── {Model}Resource.php
    └── Pages/
        ├── List{Models}.php
        ├── Create{Model}.php
        └── Edit{Model}.php
```

## Template: Resource PHP

```php
<?php

namespace App\Filament\Resources\{Model}Resource;

use App\Filament\Resources\{Model}Resource\Pages;
use App\Models\{Model};
use Filament\Resources\Resource;
use Filament\Forms\Form;
use Filament\Tables\Table;
use Filament\Forms\Components\{TextInput, Select, DatePicker};
use Filament\Tables\Columns\{TextColumn, BadgeColumn};

class {Model}Resource extends Resource
{
    protected static ?string $model = {Model}::class;

    protected static ?string $navigationIcon = 'heroicon-o-briefcase';
    
    protected static ?string $navigationGroup = '{Group}';

    protected static ?string $slug = '{kebab-model}';

    public static function form(Form $form): Form
    {
        return $form->schema([
            TextInput::make('name')
                ->required()
                ->maxLength(255),
            // Adicionar mais campos conforme necessário
        ]);
    }

    public static function table(Table $table): Table
    {
        return $table
            ->columns([
                TextColumn::make('name')
                    ->searchable()
                    ->sortable(),
                TextColumn::make('created_at')
                    ->dateTime('d/m/Y H:i')
                    ->sortable(),
            ])
            ->filters([
                // Adicionar filtros conforme necessário
            ])
            ->actions([
                Tables\Actions\EditAction::make(),
                Tables\Actions\DeleteAction::make(),
            ])
            ->bulkActions([
                Tables\Actions\BulkActionGroup::make([
                    Tables\Actions\DeleteBulkAction::make(),
                ]),
            ]);
    }

    public static function getPages(): array
    {
        return [
            'index' => Pages\List{Models}::make(),
            'create' => Pages\Create{Model}::make(),
            'edit' => Pages\Edit{Model}::make(),
        ];
    }
}
```

## Template: List Page

```php
<?php

namespace App\Filament\Resources\{Model}Resource\Pages;

use App\Filament\Resources\{Model}Resource;
use Filament\Actions;
use Filament\Resources\Pages\ListRecords;

class List{Models} extends ListRecords
{
    protected static string $resource = {Model}Resource::class;

    protected function getHeaderActions(): array
    {
        return [
            Actions\CreateAction::make(),
        ];
    }
}
```

## Regras

1. **Sempre consultar Context7** antes de usar API Filament v4:
   ```
   query: "form field types filament v4"
   query: "table column configuration filament v4"
   ```
2. **Verificar se Resource já existe** antes de criar
3. **Verificar coexistência com Livewire** — ambos podem coexistir
4. **Não conflitar com rotas** — checar `php artisan route:list`

## Context7 Queries para Filament v4

```
query: "form field custom view filament v4"
query: "table column configuration filament v4"
query: "resource pages custom filament v4"
query: "action modal filament v4"
```

## Validação

```bash
# Verificar se resource existe
find app/Filament -name "*{Model}*"

# Testar rotas
vendor/bin/sail artisan route:list --path=filament

# Verificar no browser
# /filament/resources/{kebab-model}
```
