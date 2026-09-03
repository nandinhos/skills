# Schema SQL Completo — Sistema de Agência de DJ

## DDL — PostgreSQL 15+

```sql
-- ============================================================
-- SCHEMA: dj_agency
-- Banco de Dados Relacional para Agência de DJ / Entretenimento
-- ============================================================

-- Extensões recomendadas
CREATE EXTENSION IF NOT EXISTS unaccent;      -- busca sem acento
CREATE EXTENSION IF NOT EXISTS pg_trgm;       -- fuzzy matching de nomes

-- ============================================================
-- TABELA: dre_categories
-- Classificação para DRE
-- ============================================================
CREATE TABLE dre_categories (
    id          BIGSERIAL PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    type        VARCHAR(20)  NOT NULL CHECK (type IN (
                    'RECEITA', 'DEDUCAO', 'CUSTO', 'DESPESA', 'RESULTADO'
                )),
    parent_id   BIGINT REFERENCES dre_categories(id),
    sort_order  INTEGER DEFAULT 0,
    created_at  TIMESTAMP DEFAULT NOW(),
    updated_at  TIMESTAMP DEFAULT NOW()
);

-- Dados iniciais para DRE de agência de DJ
INSERT INTO dre_categories (name, type, sort_order) VALUES
    ('Receita Bruta',           'RECEITA',    10),
    ('Deduções da Receita',     'DEDUCAO',    20),
    ('Custos dos Eventos',      'CUSTO',      30),
    ('Despesas Operacionais',   'DESPESA',    40),
    ('Resultado Financeiro',    'RESULTADO',  50);

-- ============================================================
-- TABELA: financial_categories
-- Tags de cashflow — mapeadas das planilhas
-- ============================================================
CREATE TABLE financial_categories (
    id              BIGSERIAL PRIMARY KEY,
    name            VARCHAR(100) NOT NULL,
    cashflow_tag    VARCHAR(50) UNIQUE,
    dre_category_id BIGINT REFERENCES dre_categories(id),
    created_at      TIMESTAMP DEFAULT NOW()
);

-- ============================================================
-- TABELA: people
-- Cadastro único de todas as pessoas e empresas
-- ============================================================
CREATE TABLE people (
    id          BIGSERIAL PRIMARY KEY,
    name        VARCHAR(255) NOT NULL,
    type        VARCHAR(2)   NOT NULL CHECK (type IN ('PF', 'PJ')),
    cpf_cnpj    VARCHAR(20),
    email       VARCHAR(255),
    phone       VARCHAR(30),
    address     TEXT,
    category    VARCHAR(20)  NOT NULL DEFAULT 'other' CHECK (category IN (
                    'artist', 'booker', 'client', 'supplier',
                    'employee', 'partner', 'other'
                )),
    notes       TEXT,
    -- Controle
    is_active   BOOLEAN DEFAULT TRUE,
    source      VARCHAR(50),     -- 'contratos', 'contas_receber', 'contas_pagar'
    created_at  TIMESTAMP DEFAULT NOW(),
    updated_at  TIMESTAMP DEFAULT NOW(),
    deleted_at  TIMESTAMP        -- soft delete
);

CREATE UNIQUE INDEX idx_people_cpf_cnpj ON people(cpf_cnpj) WHERE cpf_cnpj IS NOT NULL AND deleted_at IS NULL;
CREATE INDEX idx_people_name_trgm ON people USING gin(name gin_trgm_ops);
CREATE INDEX idx_people_category ON people(category);

-- ============================================================
-- TABELA: artists
-- Extensão de people para artistas/DJs
-- ============================================================
CREATE TABLE artists (
    id                  BIGSERIAL PRIMARY KEY,
    people_id           BIGINT NOT NULL REFERENCES people(id),
    stage_name          VARCHAR(255),
    genre               VARCHAR(100),
    rider_requirements  TEXT,
    bio                 TEXT,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_at          TIMESTAMP DEFAULT NOW()
);

CREATE UNIQUE INDEX idx_artists_people ON artists(people_id);

-- ============================================================
-- TABELA: bookers
-- Extensão de people para bookers
-- ============================================================
CREATE TABLE bookers (
    id                  BIGSERIAL PRIMARY KEY,
    people_id           BIGINT NOT NULL REFERENCES people(id),
    commission_rate     DECIMAL(5,2) DEFAULT 0.00,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_at          TIMESTAMP DEFAULT NOW()
);

CREATE UNIQUE INDEX idx_bookers_people ON bookers(people_id);

-- ============================================================
-- TABELA: locations
-- Cidades, estados, regiões, países
-- ============================================================
CREATE TABLE locations (
    id          BIGSERIAL PRIMARY KEY,
    city        VARCHAR(100),
    state       VARCHAR(50),
    state_code  VARCHAR(2),
    region      VARCHAR(50),
    country     VARCHAR(100) DEFAULT 'Brasil',
    country_iso VARCHAR(3)   DEFAULT 'BRA',
    created_at  TIMESTAMP DEFAULT NOW()
);

CREATE UNIQUE INDEX idx_locations_city_state ON locations(city, state_code, country_iso);

-- ============================================================
-- TABELA: venues
-- Locais de eventos
-- ============================================================
CREATE TABLE venues (
    id          BIGSERIAL PRIMARY KEY,
    location_id BIGINT REFERENCES locations(id),
    name        VARCHAR(255) NOT NULL,
    address     TEXT,
    capacity    INTEGER,
    notes       TEXT,
    created_at  TIMESTAMP DEFAULT NOW(),
    updated_at  TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_venues_location ON venues(location_id);
CREATE INDEX idx_venues_name_trgm ON venues USING gin(name gin_trgm_ops);

-- ============================================================
-- TABELA: events
-- Eventos realizados ou a realizar
-- ============================================================
CREATE TABLE events (
    id          BIGSERIAL PRIMARY KEY,
    name        VARCHAR(255) NOT NULL,
    event_date  DATE,
    venue_id    BIGINT REFERENCES venues(id),
    notes       TEXT,
    created_at  TIMESTAMP DEFAULT NOW(),
    updated_at  TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_events_date ON events(event_date);
CREATE INDEX idx_events_venue ON events(venue_id);

-- ============================================================
-- TABELA: contracts
-- Entidade central — bookings de artistas (contratos.xlsx)
-- ============================================================
CREATE TABLE contracts (
    id              BIGSERIAL PRIMARY KEY,
    -- Identificadores da planilha
    gig_code        VARCHAR(50),
    contract_number VARCHAR(50),
    week_reference  VARCHAR(10),
    -- Relacionamentos
    artist_id       BIGINT REFERENCES people(id),
    booker_id       BIGINT REFERENCES people(id),
    client_id       BIGINT REFERENCES people(id),
    event_id        BIGINT REFERENCES events(id),
    venue_id        BIGINT REFERENCES venues(id),
    -- Datas
    event_date      DATE,
    signed_at       DATE,
    sold_at         DATE,
    -- Valores
    value           DECIMAL(14,2),
    currency        VARCHAR(3) DEFAULT 'BRL',
    exchange_rate   DECIMAL(10,4) DEFAULT 1.0000,
    value_brl       DECIMAL(14,2),        -- valor convertido para BRL
    commission_rate DECIMAL(5,2),
    commission_value DECIMAL(14,2),       -- calculado: value × commission_rate / 100
    -- Status
    status          VARCHAR(20) DEFAULT 'pending' CHECK (status IN (
                        'pending', 'negotiating', 'confirmed',
                        'completed', 'cancelled'
                    )),
    -- Agência parceira
    agency          VARCHAR(100),
    -- Controle
    notes           TEXT,
    source_row      INTEGER,              -- linha original no Excel
    created_at      TIMESTAMP DEFAULT NOW(),
    updated_at      TIMESTAMP DEFAULT NOW(),
    deleted_at      TIMESTAMP
);

CREATE INDEX idx_contracts_event_date ON contracts(event_date);
CREATE INDEX idx_contracts_artist ON contracts(artist_id);
CREATE INDEX idx_contracts_booker ON contracts(booker_id);
CREATE INDEX idx_contracts_client ON contracts(client_id);
CREATE INDEX idx_contracts_status ON contracts(status);
CREATE INDEX idx_contracts_gig_code ON contracts(gig_code);

-- ============================================================
-- TABELA: accounts_receivable
-- Contas a receber (contas_a_receber.xlsx)
-- ============================================================
CREATE TABLE accounts_receivable (
    id                  BIGSERIAL PRIMARY KEY,
    -- Link com contrato
    contract_id         BIGINT REFERENCES contracts(id),
    -- Dados da planilha
    base_month          VARCHAR(7),       -- YYYY-MM
    accounting_ref      VARCHAR(50),
    event_date          DATE,
    event_name          VARCHAR(255),
    -- Relacionamentos
    artist_id           BIGINT REFERENCES people(id),
    booker_id           BIGINT REFERENCES people(id),
    client_id           BIGINT REFERENCES people(id),
    -- Parcela
    type                VARCHAR(50),
    installment_number  INTEGER DEFAULT 1,
    -- Valores
    value               DECIMAL(14,2),
    principal_amount    DECIMAL(14,2),
    amount_received     DECIMAL(14,2),
    interest_fines      DECIMAL(14,2),
    -- Datas
    original_due_date   DATE,
    current_due_date    DATE,
    paid_at             DATE,
    -- Status
    payment_status      VARCHAR(20) DEFAULT 'pending' CHECK (payment_status IN (
                            'pending', 'paid', 'partial', 'overdue', 'cancelled'
                        )),
    booking_status      VARCHAR(50),
    -- Cashflow
    cashflow_tag        VARCHAR(50),
    financial_category_id BIGINT REFERENCES financial_categories(id),
    -- Controle
    contact_info        TEXT,
    source_row          INTEGER,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_at          TIMESTAMP DEFAULT NOW(),
    deleted_at          TIMESTAMP,
    -- Calculado
    aging_days          INTEGER GENERATED ALWAYS AS (
                            CASE WHEN paid_at IS NULL AND current_due_date < CURRENT_DATE
                            THEN (CURRENT_DATE - current_due_date)
                            ELSE 0 END
                        ) STORED
);

CREATE INDEX idx_ar_contract ON accounts_receivable(contract_id);
CREATE INDEX idx_ar_client ON accounts_receivable(client_id);
CREATE INDEX idx_ar_event_date ON accounts_receivable(event_date);
CREATE INDEX idx_ar_due_date ON accounts_receivable(current_due_date);
CREATE INDEX idx_ar_status ON accounts_receivable(payment_status);

-- ============================================================
-- TABELA: accounts_payable
-- Contas a pagar (contas_a_pagar.xlsx)
-- ============================================================
CREATE TABLE accounts_payable (
    id                  BIGSERIAL PRIMARY KEY,
    -- Link com contrato (quando existir Ctr Ref.)
    contract_id         BIGINT REFERENCES contracts(id),
    -- Relacionamentos
    supplier_id         BIGINT REFERENCES people(id),
    -- Datas
    issued_at           DATE,
    due_date            DATE,
    paid_at             DATE,
    competence_date     DATE,
    event_date          DATE,
    -- Período
    year                INTEGER,
    month               INTEGER,
    -- Valores
    value_due           DECIMAL(14,2),
    value_paid          DECIMAL(14,2),
    -- Documento fiscal
    fiscal_doc_type     VARCHAR(50),      -- NF, RPA, Recibo, Contrato
    fiscal_doc_number   VARCHAR(50),
    -- Status
    status              VARCHAR(20) DEFAULT 'pending' CHECK (status IN (
                            'pending', 'approved', 'paid', 'overdue', 'cancelled'
                        )),
    -- Cashflow
    cashflow_tag        VARCHAR(50),
    cashflow_tag_2      VARCHAR(50),
    financial_category_id BIGINT REFERENCES financial_categories(id),
    account_code        VARCHAR(50),
    account_code_2      VARCHAR(50),
    -- Pagamento
    payment_method      VARCHAR(20) CHECK (payment_method IN (
                            'pix', 'ted', 'doc', 'boleto',
                            'dinheiro', 'cartao', 'cheque', 'outro'
                        )),
    cash_account        VARCHAR(50),
    -- Controle
    reconciled          BOOLEAN DEFAULT FALSE,
    description         TEXT,
    payee_info          TEXT,
    notes               TEXT,
    source_row          INTEGER,
    created_at          TIMESTAMP DEFAULT NOW(),
    updated_at          TIMESTAMP DEFAULT NOW(),
    deleted_at          TIMESTAMP
);

CREATE INDEX idx_ap_contract ON accounts_payable(contract_id);
CREATE INDEX idx_ap_supplier ON accounts_payable(supplier_id);
CREATE INDEX idx_ap_due_date ON accounts_payable(due_date);
CREATE INDEX idx_ap_event_date ON accounts_payable(event_date);
CREATE INDEX idx_ap_status ON accounts_payable(status);
CREATE INDEX idx_ap_year_month ON accounts_payable(year, month);

-- ============================================================
-- VIEW: dre_monthly
-- Visão consolidada para geração do DRE
-- ============================================================
CREATE VIEW dre_monthly AS
SELECT
    DATE_TRUNC('month', ar.paid_at)     AS period,
    dc.name                             AS dre_category,
    dc.type                             AS category_type,
    fc.name                             AS financial_category,
    SUM(ar.amount_received)             AS total_received,
    COUNT(ar.id)                        AS transactions
FROM accounts_receivable ar
LEFT JOIN financial_categories fc ON ar.financial_category_id = fc.id
LEFT JOIN dre_categories dc ON fc.dre_category_id = dc.id
WHERE ar.payment_status = 'paid'
  AND ar.deleted_at IS NULL
GROUP BY 1, 2, 3, 4

UNION ALL

SELECT
    DATE_TRUNC('month', ap.paid_at)     AS period,
    dc.name                             AS dre_category,
    dc.type                             AS category_type,
    fc.name                             AS financial_category,
    -SUM(ap.value_paid)                 AS total_received,
    COUNT(ap.id)                        AS transactions
FROM accounts_payable ap
LEFT JOIN financial_categories fc ON ap.financial_category_id = fc.id
LEFT JOIN dre_categories dc ON fc.dre_category_id = dc.id
WHERE ap.status = 'paid'
  AND ap.deleted_at IS NULL
GROUP BY 1, 2, 3, 4;

-- ============================================================
-- VIEW: cashflow_projection
-- Projeção de fluxo de caixa
-- ============================================================
CREATE VIEW cashflow_projection AS
SELECT
    current_due_date    AS date,
    'receivable'        AS type,
    value               AS amount,
    payment_status      AS status,
    client_id           AS person_id
FROM accounts_receivable
WHERE deleted_at IS NULL

UNION ALL

SELECT
    due_date            AS date,
    'payable'           AS type,
    -value_due          AS amount,
    status              AS status,
    supplier_id         AS person_id
FROM accounts_payable
WHERE deleted_at IS NULL

ORDER BY date;
```

---

## Índice de Tabelas

| Tabela | Descrição | Linhas Estimadas |
|---|---|---|
| dre_categories | Classificação DRE | ~20 |
| financial_categories | Tags de cashflow | ~50 |
| people | Todas as pessoas/empresas | ~500 |
| artists | DJs e artistas | ~100 |
| bookers | Bookers | ~20 |
| locations | Cidades/estados | ~200 |
| venues | Locais de evento | ~300 |
| events | Eventos | ~1.000/ano |
| contracts | Contratos/bookings | ~1.000/ano |
| accounts_receivable | Parcelas a receber | ~2.000/ano |
| accounts_payable | Despesas | ~3.000/ano |
