---
name: laravel-migration-planner
description: >
  Techlead sênior especialista em modernização de arquiteturas PHP/Laravel legadas para a fundação
  estável do Laravel 13 (PHP 8.4+). Aplica o Strangler Fig Pattern para migrações zero-downtime,
  audita breaking changes upstream via Context7 MCP, define contratos canônicos com tipagem estrita
  e formaliza a transição em 4 gates bloqueantes RFC 2119.
version: 2.0.0
compatibility:
  - Context7 MCP (consulta a breaking changes e docs oficiais do Laravel 13 / PHP 8.4)
  - Pest PHP v3 (testes comportamentais e testes de arquitetura)
  - Antigravity CLI (agy)
  - Claude Code & DSH
---

# Laravel Migration Planner v2.0
### Engenharia Sênior de Migração para Laravel 13 Estável (PHP 8.4+) & Strangler Fig Pattern

Esta skill define o protocolo determinístico para planejar e executar a modernização de sistemas legados (Laravel 5.x–10.x ou PHP legado) para a base moderna do **Laravel 13 Estável** rodando sobre **PHP 8.4+**, garantindo **Zero-Downtime** e integridade contínua de dados.

> **Princípio Central (Ponytail Mode):**
> *Migração não é reescrita cega. É isolamento cirúrgico de contratos, preservação do banco e estrangulamento progressivo do legado com testes de regressão.*

---

## 1. O Padrão Arquitetural Alvo: Laravel 13 + PHP 8.4

Toda migração planejada sob esta skill DEVE convergir estritamente para a arquitetura nativa do Laravel 13:

### 1.1 Configuração Ultra-Lean em `bootstrap/app.php`
- **PROIBIDO (NÃO DEVE):** Criar `app/Http/Kernel.php`, `app/Exceptions/Handler.php`, `EventServiceProvider` ou `RouteServiceProvider`.
- **OBRIGATÓRIO (DEVE):** Configurar rotas, middlewares globais/grupos e tratamento de exceções de forma fluente no ponto de entrada único:
  ```php
  <?php

  use Illuminate\Foundation\Application;
  use Illuminate\Foundation\Configuration\Exceptions;
  use Illuminate\Foundation\Configuration\Middleware;

  return Application::configure(basePath: dirname(__DIR__))
      ->withRouting(
          web: __DIR__.'/../routes/web.php',
          api: __DIR__.'/../routes/api.php',
          commands: __DIR__.'/../routes/console.php',
          health: '/up',
      )
      ->withMiddleware(function (Middleware $middleware): void {
          // Aliases, trust proxies, CORS nativo
      })
      ->withExceptions(function (Exceptions $exceptions): void {
          // Renderers semânticos e handlers de exceção
      })->create();
  ```

### 1.2 Recursos de PHP 8.4 & Tipagem Estrita
- `declare(strict_types=1);` em todos os novos arquivos PHP.
- **Property Hooks** e **Asymmetric Visibility** (`public private(set)`) para encapsulamento de modelos e DTOs.
- DTOs e eventos de domínio instanciados como classes `readonly`.
- Eloquent Casts obrigatoriamente definidos pelo método nativo `protected function casts(): array` (nunca pela propriedade `$casts`).
- Migrations anônimas obrigatórias (`return new class extends Migration`).

---

## 2. Metodologia: Strangler Fig Pattern (Zero-Downtime)

Fica terminantemente proibido o modelo tradicional "Big Bang" (meses de desenvolvimento isolado sem ir para produção). A migração opera pelo padrão de **estrangulamento incremental**:

```text
               Tráfego de Produção
                       │
                       ▼
       ┌────────────────────────────────┐
       │   Reverse Proxy / API Gateway  │ (Nginx / Caddy / Cloudflare)
       └───────────────┬────────────────┘
                       │
             ┌─────────┴─────────┐
             ▼                   ▼
    [Rotas Migradas]     [Rotas Pendentes]
             │                   │
             ▼                   ▼
     Laravel 13 Core      Sistema Legado
     (PHP 8.4 / Pest)     (PHP Antigo)
             │                   │
             └─────────┬─────────┘
                       │
                       ▼
            Base de Dados / Storage
           (Coexistência Transacional)
```

---

## 3. Os 4 Gates Bloqueantes (RFC 2119)

A execução do planejamento de migração obedece a 4 gates obrigatórios:

```text
[SISTEMA LEGADO]
       │
       ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 0: INVENTÁRIO DO LEGADO & SCHEMA DUMP             │
 │ → Mapeamento de dependências, tabelas e regras core    │
 └───────────────────────┬────────────────────────────────┘
                         ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 1: AUDITORIA UPSTREAM VIA CONTEXT7 MCP            │
 │ → Validação formal de pacotes contra Laravel 13/PHP 8.4│
 └───────────────────────┬────────────────────────────────┘
                         ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 2: CONTRATOS CANÔNICOS & DTOs TIPADOS             │
 │ → Schemas estáveis de entrada/saída entre módulos      │
 └───────────────────────┬────────────────────────────────┘
                         ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 3: PLANO ATÔMICO DE ESTRANGULAMENTO & SUÍTE PEST  │
 │ → Milestones curtos com testes de arquitetura (arch()) │
 └────────────────────────────────────────────────────────┘
```

---

### GATE 0: Inventário do Legado & Schema Dump
**Objetivo:** Obter a fotografia exata do código e dos dados antes de planejar.

**Coleta Obrigatória:**
1. Manifests: `composer.json`, `package.json`.
2. Extensões de PHP obrigatórias e drivers de banco em uso.
3. Dump da estrutura do banco (tabelas, chaves estrangeiras, triggers, views).
4. Rotas e entrypoints públicos (APIs consumidas por apps mobile, SPAs ou terceiros).

**BLOQUEADO SE:** O usuário ou equipe não fornecer o schema do banco ou se as dependências externas forem desconhecidas.

---

### GATE 1: Auditoria Upstream & Verificação Dinâmica de Versão via Context7 MCP
**Objetivo:** Eliminar suposições, identificar a versão estável mais recente do Laravel e auditar breaking changes.

**Ações Determinísticas:**
1. **Verificação Dinâmica de Versão Upstream:**
   - Consultar via **Context7 MCP** ou Packagist a versão estável mais recente do framework (`laravel/framework`) e do runtime (`php`).
   - Se o ecossistema estiver em um release mais novo (ex: Laravel 13, 14...), o alvo da migração se auto-adapta dinamicamente ao release estável mais recente, sem depender de documentação estática fixa.
   - Emite o *Upstream Drift Report*: `Origem Legada: Laravel X.x (PHP Y.y) ➔ Alvo Upstream: Laravel Z.z (PHP W.w)`.
2. **Auditoria de Breaking Changes Upstream:**
   - Consultar as breaking changes oficiais acumuladas no Context7 (`laravel/docs/upgrade`).
   - Mapear cada pacote do `composer.json` legado contra o ecossistema estável alvo:
     | Pacote Legado | Situação no Laravel Alvo | Substituição Recomendada |
     |---|---|---|
     | `cartalyst/sentinel` ou `zent/auth` | Deprecated / Incompatível | Autenticação nativa Laravel / Sanctum / Breeze |
     | `barryvdh/laravel-cors` | Obsoleto | CORS nativo em `bootstrap/app.php` |
     | `predis/predis` | Desnecessário | Extensão `phpredis` nativa |
     | `maatwebsite/excel` (v2 antiga) | Incompatível | Laravel-Excel v3+ ou Fast-Excel |
     | `fzaninotto/faker` | Abandonado | `fakerphp/faker` nativo |

**BLOQUEADO SE:** Prescrever pacotes sem suporte comprovado à versão estável mais recente do Laravel e PHP na documentação oficial.

---

### GATE 2: Contratos Canônicos & DTOs Tipados
**Objetivo:** Isolar o que cada subsistema faz antes de reescrever a lógica interna.

Para cada módulo a migrar, define-se:
1. **Contrato de API / Entrada:** Schemas JSON validados por Form Requests estritos.
2. **DTOs Internos:** Objetos `readonly` tipados para transitar dados entre camadas.
3. **Invariantes de Persistência:** Regras que não podem quebrar nas tabelas existentes.

**Exemplo de DTO Canônico (PHP 8.4):**
```php
<?php

declare(strict_types=1);

namespace App\Domain\Contratos\DTO;

readonly class AtualizarContratoDTO
{
    public function __construct(
        public string $uuid,
        public float $valorTotal,
        public string $status,
        public ?\DateTimeImmutable $dataExpiracao = null,
    ) {}
}
```

**BLOQUEADO SE:** As APIs migradas expuserem payloads sem validação ou dependerem de mutações diretas sem DTOs.

---

### GATE 3: Plano Atômico de Estrangulamento & Suíte Pest
**Objetivo:** Gerar um cronograma fatiado em entregas curtas com testes contínuos de regressão.

**Diretrizes de Fatiamento (Milestones com Tags de Esforço):**
- As fases devem ser quebradas em sprints de 1 a 2 semanas.
- Toda tarefa DEVE possuir a etiqueta de esforço computacional: `[effort: low | medium | high]`.
- Obrigatoriedade de **Testes de Arquitetura com Pest**:
  ```php
  arch('controllers não acessam queries diretamente')
      ->expect('App\Http\Controllers')
      ->not->toUse('Illuminate\Support\Facades\DB');

  arch('models usam casts nativos do Laravel 13')
      ->expect('App\Models')
      ->toHaveMethod('casts');
  ```

---

## 4. Artefato Consolidado: `MIGRATION-SPEC.md`

Todo o planejamento é gerado em um único artefato canônico auditável:

```markdown
# Especificação e Plano de Migração: [Nome do Projeto]
**Origem:** [Versão Legada] ➔ **Destino:** Laravel 13 Estável (PHP 8.4+)

## 1. Matriz de Dependências & Upgrade Path (Upstream Context7)
- [Tabela de pacotes auditados e alternativas oficiais]

## 2. Estratégia de Gateway & Coexistência de Banco (Strangler Fig)
- [Configuração do Reverse Proxy e mapeamento de rotas]

## 3. Contratos Canônicos dos Módulos Críticos
- [Definições de DTOs, Form Requests e Resources]

## 4. Plano de Fases Atômicas (com Effort Tags)
- [ ] Fase 1: Setup do Laravel 13 Base e Conexão de Dados [effort: low]
- [ ] Fase 2: Migração do Bounded Context de Autenticação/Usuários [effort: medium]
- [ ] Fase 3: Migração do Módulo Central [Nome] com Pest Tests [effort: high]
- [ ] Fase 4: Cutover no Gateway e Desativação do Legado [effort: low]

## 5. Script de Rollback e Segurança
- [Procedimento imediato caso ocorra anomalia em produção]
```