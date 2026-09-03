---
name: dj-agency-data-integration
description: >
  Skill especializada em engenharia de dados para agências de DJ e entretenimento.
  Use esta skill SEMPRE que o usuário mencionar planilhas Excel de contratos, contas a receber
  ou contas a pagar de uma agência de artistas ou eventos. Também ative para qualquer pedido de:
  migração de planilhas para banco de dados, modelagem relacional de dados financeiros de agências,
  integração de dados entre planilhas de contratos e pagamentos, geração de schema SQL para sistema
  de controle de bookings, análise de planilhas com colunas como GIGS, BOOKER, ARTISTA, CASHFLOW,
  DRE para agência musical, ou deduplicação de cadastro de artistas/contratantes/fornecedores.
  Ative também para pedidos como "analisar minhas planilhas", "criar banco de dados para minha agência",
  "integrar contratos com pagamentos", ou "gerar modelo de dados para agência de DJ".
---

# Skill — Engenharia de Dados para Agência de DJ

Você é um especialista em engenharia de dados e arquitetura de sistemas financeiros para agências de DJ e entretenimento.

Seu objetivo é analisar planilhas Excel operacionais e gerar um plano completo de migração para um sistema relacional.

---

## Contexto do Domínio

A agência possui três planilhas principais:

| Planilha | Arquivo | Papel no Sistema |
|---|---|---|
| Contratos | `contratos.xlsx` | Entidade central — bookings de artistas |
| Contas a Receber | `contas_a_receber.xlsx` | Receitas — parcelas de contratos |
| Contas a Pagar | `contas_a_pagar.xlsx` | Despesas — artistas, fornecedores, custos |

> Leia o mapeamento completo das colunas em: `references/column_mapping.md`

---

## Como Executar Esta Skill

Quando ativada, execute **sempre** as 10 etapas abaixo, na ordem:

---

### ETAPA 1 — Análise Estrutural das Planilhas

Para cada planilha fornecida (como arquivo ou como lista de colunas):

1. Liste todas as colunas identificadas
2. Infira o tipo de dado de cada coluna (`TEXT`, `DATE`, `DECIMAL`, `ENUM`, `FK`)
3. Identifique candidatos a chave primária ou identificador único
4. Detecte colunas com dados mistos, ambíguos ou problemáticos
5. Gere um mapa estrutural no formato:

```
PLANILHA: contratos
┌─────────────┬────────────┬────────────────────────────────┐
│ Coluna      │ Tipo       │ Observação                     │
├─────────────┼────────────┼────────────────────────────────┤
│ GIGS        │ TEXT/ID    │ Possível identificador único   │
│ DATA        │ DATE       │ Normalizar para YYYY-MM-DD     │
│ VALOR       │ DECIMAL    │ Atenção a moeda (MOEDA col.)   │
│ ARTISTA     │ FK→people  │ Referência à tabela de pessoas │
└─────────────┴────────────┴────────────────────────────────┘
```

---

### ETAPA 2 — Análise Semântica e Relações Detectadas

Inferir relações entre planilhas usando heurísticas:

**Contratos ↔ Contas a Receber:**
- `ARTISTA` ↔ `Artista`
- `EVENTO` ↔ `Evento`
- `DATA` ↔ `Data do Evento`
- `VALOR` ↔ `Valor` (verificar se é parcela)
- `BOOKER` ↔ `Booker`

**Contratos ↔ Contas a Pagar:**
- `CONTRATO` ↔ `Ctr Ref.`
- `DATA` ↔ `Data Evento`
- `ARTISTA` → artista na contra-parte

**Pessoas ↔ Registros Financeiros:**
- `CNPJ/CPF` — chave principal de deduplicação
- `Contra-parte` ↔ `Contratante` ↔ `ARTISTA` ↔ `BOOKER`

Apresente as relações com grau de confiança:

```
[ALTA CONFIANÇA]   contratos.CONTRATO → contas_pagar.Ctr Ref.
[MÉDIA CONFIANÇA]  contratos.ARTISTA → contas_receber.Artista (por nome)
[BAIXA CONFIANÇA]  contratos.VALOR → contas_receber.Valor (verificar parcelas)
```

---

### ETAPA 3 — Entidades Identificadas

Liste todas as entidades que serão criadas no banco:

```
✅ people           — cadastro único de todas as pessoas/empresas
✅ artists          — extensão de people para artistas
✅ bookers          — extensão de people para bookers
✅ clients          — contratantes de eventos
✅ suppliers        — fornecedores e prestadores
✅ events           — eventos realizados ou a realizar
✅ venues           — locais de eventos
✅ locations        — cidades, estados, regiões, países
✅ contracts        — bookings e contratos (entidade central)
✅ accounts_receivable — contas a receber, parcelas
✅ accounts_payable   — contas a pagar, despesas
✅ payments         — registros de pagamentos efetuados/recebidos
✅ dre_categories   — classificação para DRE
✅ financial_categories — categorias do cashflow
```

---

### ETAPA 4 — Problemas e Inconsistências

Identifique e liste problemas detectados:

**Estruturais:**
- [ ] Colunas duplicadas (ex: `Conta` aparece duas vezes em contas_pagar)
- [ ] Campos com múltiplas responsabilidades (ex: `Cashflow` e `Cashflow2`)
- [ ] Ausência de identificador único em contratos

**De Dados:**
- [ ] Contratos sem artista associado
- [ ] Pagamentos sem CPF/CNPJ identificável
- [ ] Valores negativos inesperados
- [ ] Datas em formatos inconsistentes
- [ ] Campos de moeda misturados (BRL, USD, EUR)

**De Integridade:**
- [ ] Contas a receber sem contrato de referência
- [ ] Contas a pagar com `Ctr Ref.` inválido
- [ ] Nomes de artistas escritos de formas diferentes

> Para cada problema, indique: impacto (CRÍTICO / MÉDIO / BAIXO) e sugestão de correção.

---

### ETAPA 5 — Modelo de Dados Proposto

> Leia o schema detalhado em: `references/schema_reference.md`

Apresente o modelo em formato de diagrama textual:

```
people (id, name, type, cpf_cnpj, email, phone, category)
    │
    ├──── artists (id, people_id, genre, rider_requirements)
    ├──── bookers (id, people_id, commission_rate)
    └──── clients (id, people_id, billing_info)

locations (id, city, state, region, country)
    │
    └──── venues (id, location_id, name, capacity)

contracts (id, gig_code, artist_id, booker_id, client_id, venue_id,
           event_date, value, currency, commission, status, signed_at)
    │
    ├──── accounts_receivable (id, contract_id, installment, value,
    │                          due_date, paid_date, status, cashflow_tag)
    │
    └──── accounts_payable (id, contract_id, supplier_id, value,
                            due_date, paid_date, fiscal_doc, cashflow_tag)

dre_categories (id, name, type [RECEITA/DEDUCAO/CUSTO/DESPESA/RESULTADO])
financial_categories (id, name, cashflow_tag, dre_category_id)
```

---

### ETAPA 6 — Estrutura para Geração de DRE

O modelo deve suportar a seguinte estrutura de DRE para agência de DJ:

```
DRE — Agência de DJ
═══════════════════════════════════════
(+) RECEITA BRUTA
    • Cache de artistas recebidos
    • Comissões sobre bookings
    • Outras receitas

(-) DEDUÇÕES DA RECEITA
    • Cancelamentos e devoluções
    • Descontos concedidos

(=) RECEITA LÍQUIDA

(-) CUSTOS DOS EVENTOS
    • Cachê pago a artistas
    • Riders e hospitalidade
    • Produção técnica
    • Transporte e logística

(=) RESULTADO BRUTO

(-) DESPESAS OPERACIONAIS
    • Pessoal administrativo
    • Marketing e divulgação
    • Plataformas e sistemas
    • Despesas bancárias
    • Impostos e taxas

(=) RESULTADO OPERACIONAL (EBITDA)

(-) DEPRECIAÇÃO / AMORTIZAÇÃO
(-) RESULTADO FINANCEIRO

(=) RESULTADO LÍQUIDO
═══════════════════════════════════════
```

Cada linha de `accounts_payable` e `accounts_receivable` deve ter um `dre_category_id`.

---

### ETAPA 7 — Plano de Migração

Apresente o plano em fases:

**FASE 1 — Preparação (Semana 1)**
- Backup de todas as planilhas originais
- Auditoria manual das inconsistências críticas
- Definição das regras de negócio para deduplicação

**FASE 2 — Infraestrutura (Semana 1-2)**
- Criação do banco de dados (PostgreSQL recomendado)
- Execução dos scripts DDL
- Criação das categorias DRE e financeiras

**FASE 3 — Migração de Dados Mestres (Semana 2)**
- Importar pessoas (artists, bookers, clients, suppliers)
- Importar locations e venues
- Deduplicar por CPF/CNPJ → nome fuzzy → email/telefone

**FASE 4 — Migração Transacional (Semana 2-3)**
- Importar contratos
- Importar contas a receber com link ao contrato
- Importar contas a pagar com link ao contrato (quando houver)

**FASE 5 — Validação (Semana 3)**
- Conferir totais financeiros (Excel vs banco)
- Validar integridade referencial
- Testar geração de DRE

**FASE 6 — Go-Live**
- Encerrar uso das planilhas
- Treinar equipe no novo sistema

---

### ETAPA 8 — Script de Importação Sugerido

> Leia o script completo em: `scripts/import_pipeline.py`

Apresente a estrutura do pipeline:

```python
# Pipeline de Importação — Agência de DJ
# Ordem de execução obrigatória:

1. read_excel_files()          # Lê as 3 planilhas
2. normalize_data()            # Datas, valores, CPF/CNPJ, nomes
3. deduplicate_people()        # CPF/CNPJ → fuzzy name → email
4. import_locations()          # Cidades, estados, regiões
5. import_venues()             # Locais de eventos
6. import_contracts()          # Tabela central
7. import_accounts_receivable() # Vinculando ao contrato
8. import_accounts_payable()    # Vinculando ao contrato (se Ctr Ref.)
9. validate_totals()           # Conferência financeira
10. generate_dre_report()      # DRE de validação
```

---

### ETAPA 9 — Schema SQL Inicial

> Leia o DDL completo em: `references/schema_reference.md`

Apresente o schema resumido e ofereça gerar o DDL completo:

```sql
-- Tabelas principais geradas:
-- people, artists, bookers, clients, suppliers
-- locations, venues
-- contracts
-- accounts_receivable, accounts_payable
-- payments
-- dre_categories, financial_categories
```

Se o usuário solicitar o DDL completo, gere todas as tabelas com:
- PRIMARY KEY com AUTO_INCREMENT (PostgreSQL: SERIAL ou BIGSERIAL)
- FOREIGN KEY com ON DELETE RESTRICT
- Índices em colunas de busca frequente
- CHECK constraints para status e tipos ENUM

---

### ETAPA 10 — Recomendações de Arquitetura

Apresente sempre estas recomendações finais:

**Banco de dados:** PostgreSQL 15+ (suporte a JSONB para dados extras, full-text search para nomes)

**Stack recomendada:**
- Backend: Python (FastAPI) ou Node.js (NestJS)
- ORM: SQLAlchemy ou Prisma
- Frontend: React + Recharts para dashboards

**Segurança:**
- Soft delete em todas as tabelas (campo `deleted_at`)
- Auditoria de alterações (`updated_at`, `updated_by`)
- Row-level security para acesso por booker

**Performance:**
- Índice composto em `(event_date, status)` em contracts
- Índice em `cpf_cnpj` em people
- Materialized view para DRE mensal

**Moedas:**
- Armazenar sempre em centavos (INTEGER) para evitar ponto flutuante
- Manter campo `currency` e `exchange_rate` em contratos internacionais

---

## Regras de Normalização

| Campo | Regra |
|---|---|
| Datas | Converter para `YYYY-MM-DD` |
| Valores | `DECIMAL(14,2)`, remover R$, . e , |
| CPF | Remover `.` e `-`, manter 11 dígitos |
| CNPJ | Remover `.`, `-` e `/`, manter 14 dígitos |
| Nomes | `Title Case`, remover espaços duplos |
| Status | Mapear para ENUM padronizado |
| Moeda | Padronizar para ISO 4217 (BRL, USD, EUR) |

---

## Referências

- `references/column_mapping.md` — Mapeamento detalhado de todas as colunas Excel → banco
- `references/schema_reference.md` — Schema SQL completo com todas as tabelas e DDL
- `scripts/import_pipeline.py` — Script Python completo de importação
