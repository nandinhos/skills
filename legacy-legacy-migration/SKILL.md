---
name: legacy-legacy-migration
description: >
  Análise completa de sistemas PHP legados para migração para Laravel 13 + TALL Stack.
  Use quando o usuário mencionar: "migração legacy", "migrar sistema legado para Laravel",
  "analisar sistema antigo para modernizar", "converter PHP legado para Laravel 13",
  "planejar migração de banco de dados legado", "roadmap de migração modular",
  "Laravel Boost para análise de migração", ou quando houver necessidade de
  documentar sistema legado antes de migrar para Laravel 13 (PHP 8.4) com Livewire 4 e Alpine.js.
compatibility:
  - Context7 MCP (validação de docs Laravel 13/PHP 8.4)
  - Laravel Boost MCP (análise e sugestões de migração)
  - Claude Code com tools disponíveis
---

# Legacy Legacy Migration Skill

## Visão Geral

Esta skill executa análise completa de sistemas PHP legados para gerar documentação técnica e roadmap de migração para Laravel 13 (PHP 8.4) usando TALL Stack (Livewire 4, Alpine.js, Tailwind CSS).

**Princípio**: Compreensão antes de modificação. Segurança antes de produtividade.

---

## Fluxo de Execução (Ordem Obrigatória)

### FASE 1: PREPARAÇÃO

1. **Identificar Projeto Legado**
   - Detectar diretório do sistema legado
   - Verificar presença de schema SQL (dump)
   - Identificar estrutura atual (MVC, procedural, etc)

2. **Verificar Laravel Boost**
   - Se não configurado, fornecer instruções de instalação
   - Configurar conexão com projeto legado

### FASE 2: ANÁLISE DO LEGADO

3. **Scanner de Código**
   - Mapear todos os arquivos PHP
   - Identificar dependências ( Composer, includes, requires)
   - Classificar padrões de código (MVC, procedural, etc)
   - Detectar bibliotecas externas (PHPMailer, TCPDF, etc)

4. **Mapeamento de Módulos**
   - Identificar funcionalidades por pasta/namespace
   - Mapear tabelas do banco (a partir do schema SQL)
   - Identificar dependências entre módulos
   - Detectar pontos de integração externos

5. **Análise de Pontos Críticos**
   - Identificar código com acoplamento forte
   - Detectar dependências ocultas
   - Mapear queries SQL inline
   - Identificar código não testável

### FASE 3: INSTALAÇÃO LARAVEL

6. **Fresh Install Laravel 13**
   - Criar projeto Laravel na raiz do legado
   - Configurar conexão com banco legado
   - NÃO executar migrations ainda

### FASE 4: LARAVEL BOOST ANALYSIS

7. **Execução de Boost**
   - Executar análise estática via Laravel Boost
   - Obter suggestions de refatoração
   - Gerar plano de migração de banco
   - Identificar oportunidades de performance

### FASE 5: GERAÇÃO DE SPECS CANÔNICAS

8. **Criação de Contratos**
   - Para cada módulo identificado:
     - Gerar Contract ID (MOD-001, MOD-002, ...)
     - Criar especificação em YAML/JSON
     - Definir acceptance criteria
     - Mapear dependências entre módulos

9. **Dependency Graph**
   - Criar grafo de dependências entre módulos
   - Identificar ordem de migração segura
   - Detectar módulos blockers

### FASE 6: VALIDAÇÃO E EXPORTAÇÃO

10. **Validação Humana**
    - Apresentar specs geradas
    - Aguardar confirmação antes de próximos passos
    - Registrar feedback

11. **Exportação**
    - Gerar SPECS.md completo
    - Criar MIGRATION-ROADMAP.md
    - Gerar README.md com instruções para qualquer LLM

---

## Contrato Canônico (Template)

Cada módulo terá:

```yaml
contract_id: MOD-001
module_name: "Nome do Módulo"
description: "Descrição breve"

dependencies:
  - MOD-000  # depende de

database:
  tables: ["nome_tabela"]
  relationships:
    - type: hasMany|hasOne|belongsTo
      target: MOD-002

files:
  controllers: ["path/to/Controller.php"]
  models: ["path/to/Model.php"]
  views: ["path/to/view.php"]

acceptance_criteria:
  - "Critério 1 verificável"
  - "Critério 2 verificável"

migration_strategy:
  type: "lift-shift|rewrite|gradual"
  risk: "low|medium|high"
  effort: "small|medium|large"
```

---

## Validações e Trav

### Regras de Segurança

- ❌ **NUNCA** escrever em código legado sem permissão explícita
- ❌ **NUNCA** executar migrations automaticamente
- ❌ **NUNCA** fazer commits automáticos
- ❌ **NUNCA** modificar arquivos de configuração sem aprovação
- ✅ Modo **read-only** para análise inicial
- ✅ Validação humana **OBRIGATÓRIA** entre fases
- ✅ **Rollback** imediato em caso de violação

### Checkpoints Obrigatórios

| Fase | Checkpoint |
|------|-----------|
| Antes de instalar Laravel | Aprovação do usuário |
| Antes de gerar specs | Aprovação do usuário |
| Antes de qualquer escrita | Aprovação do usuário |

---

## Integrações

### Context7 MCP
- Validar API Laravel 13
- Verificar convenções PHP 8.4
- Buscar documentação de componentes Livewire 4

### Laravel Boost MCP
- Análise estática de código
- Suggestions de refatoração
- Plano de migração de banco
- Identificação de performance bottlenecks

---

## Output Esperado

```
legacy-migration/
├── SPECS/
│   ├── MOD-001.yaml
│   ├── MOD-002.yaml
│   └── ...
├── dependency-graph.yaml
├── MIGRATION-ROADMAP.md
├── database-mapping.md
└── README.md
```

---

## Resolução de Problemas

### Se não há schema SQL
1. Solicitar ao usuário o dump do banco
2. Ou gerar a partir do código (se possível)

### Se Laravel Boost não responde
1. Verificar configuração do MCP
2. Fornecer comandos de diagnóstico

### Se código legado muito acoplado
1. Documentar como "módulo de alto risco"
2. Sugerir migração gradual
3. Marcar para revisão manual

---

## Uso por Outras LLMs

A skill gera documentação estruturada que qualquer LLM pode usar:

1. **SPECS.yaml** → Implementação modular
2. **MIGRATION-ROADMAP.md** → Ordem de execução
3. **database-mapping.md** → Models e relacionamentos
4. **README.md** → Instruções gerais
