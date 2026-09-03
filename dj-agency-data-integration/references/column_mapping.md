# Mapeamento de Colunas — Excel → Banco de Dados

## contratos.xlsx

| Coluna Excel | Campo no Banco | Tabela | Tipo | Observações |
|---|---|---|---|---|
| GIGS | gig_code | contracts | VARCHAR(50) | Identificador do booking |
| SEMANA | week_reference | contracts | VARCHAR(10) | Semana do calendário |
| STATUS | status | contracts | ENUM | Ver mapa de status abaixo |
| BOOKER | booker_id | contracts | FK→people | Normalizar nome, criar se não existir |
| AGE | agency | contracts | VARCHAR(100) | Nome da agência parceira |
| CONTRATO | contract_number | contracts | VARCHAR(50) | Número do contrato |
| ASSIN | signed_at | contracts | DATE | Data de assinatura |
| VENDA | sold_at | contracts | DATE | Data de fechamento da venda |
| DATA | event_date | contracts | DATE | Data do evento |
| ARTISTA | artist_id | contracts | FK→people | Normalizar nome |
| VALOR | value | contracts | DECIMAL(14,2) | Valor do cachê |
| MOEDA | currency | contracts | VARCHAR(3) | ISO 4217: BRL, USD, EUR |
| COMISSÃO | commission_rate | contracts | DECIMAL(5,2) | Percentual de comissão |
| LOCAL | venue_id | contracts | FK→venues | Criar venue se não existir |
| EVENTO | event_name | events | VARCHAR(255) | Nome do evento |
| CIDADE | city | locations | VARCHAR(100) | Normalizar |
| ESTADO | state | locations | VARCHAR(2) | Sigla UF |
| REGIÃO | region | locations | VARCHAR(50) | Norte, Sul, etc. |
| PAÍS | country | locations | VARCHAR(3) | ISO 3166: BRA, USA |

### Mapa de Status — contracts.status

| Excel | Banco |
|---|---|
| Confirmado / CONF | confirmed |
| Pendente / PEND | pending |
| Cancelado / CANC | cancelled |
| Em negociação | negotiating |
| Concluído / DONE | completed |

---

## contas_a_receber.xlsx

| Coluna Excel | Campo no Banco | Tabela | Tipo | Observações |
|---|---|---|---|---|
| Mês base | base_month | accounts_receivable | VARCHAR(7) | YYYY-MM |
| Booker | booker_id | accounts_receivable | FK→people | |
| Status Booking | booking_status | accounts_receivable | VARCHAR(50) | Ref. ao contrato |
| Registro Contábil | accounting_ref | accounts_receivable | VARCHAR(50) | |
| Data do Evento | event_date | accounts_receivable | DATE | Usar para link com contrato |
| Artista | artist_id | accounts_receivable | FK→people | |
| Evento | event_name | accounts_receivable | VARCHAR(255) | |
| Contratante | client_id | accounts_receivable | FK→people | |
| Cnpj/Cpf | cpf_cnpj | people | VARCHAR(20) | Chave de deduplicação |
| Tipo | type | accounts_receivable | VARCHAR(50) | Tipo do recebimento |
| Parcela | installment_number | accounts_receivable | INTEGER | Nº da parcela |
| Valor | value | accounts_receivable | DECIMAL(14,2) | |
| Venc. original | original_due_date | accounts_receivable | DATE | |
| Venc. atual | current_due_date | accounts_receivable | DATE | |
| Status Pagto | payment_status | accounts_receivable | ENUM | Ver mapa abaixo |
| Aging | aging_days | accounts_receivable | INTEGER | Calcular automaticamente |
| Data Pagto | paid_at | accounts_receivable | DATE | |
| Valor recebido | amount_received | accounts_receivable | DECIMAL(14,2) | |
| Valor principal | principal_amount | accounts_receivable | DECIMAL(14,2) | |
| Juros/Multas | interest_fines | accounts_receivable | DECIMAL(14,2) | |
| Contato / E-mail / Telefone | contact_info | people | TEXT | Separar email e telefone |
| Cashflow | cashflow_tag | accounts_receivable | FK→financial_categories | |

### Mapa de Status — accounts_receivable.payment_status

| Excel | Banco |
|---|---|
| Pago / Recebido | paid |
| Em aberto / Pendente | pending |
| Vencido / Em atraso | overdue |
| Parcialmente pago | partial |
| Cancelado | cancelled |

---

## contas_a_pagar.xlsx

| Coluna Excel | Campo no Banco | Tabela | Tipo | Observações |
|---|---|---|---|---|
| Conc. | reconciled | accounts_payable | BOOLEAN | Conciliado bancário |
| Ano | year | accounts_payable | INTEGER | Extrair de data |
| Mês | month | accounts_payable | INTEGER | Extrair de data |
| Status | status | accounts_payable | ENUM | Ver mapa abaixo |
| Conta (1ª) | account_code | accounts_payable | VARCHAR(50) | Código de conta contábil |
| Data devida | due_date | accounts_payable | DATE | |
| Data Pagto | paid_at | accounts_payable | DATE | |
| Emissão | issued_at | accounts_payable | DATE | Data de emissão do doc. |
| Valor devido | value_due | accounts_payable | DECIMAL(14,2) | |
| Valor pago | value_paid | accounts_payable | DECIMAL(14,2) | |
| Contra-parte | supplier_id | accounts_payable | FK→people | Quem recebe o pagamento |
| Cnpj / Cpf | cpf_cnpj | people | VARCHAR(20) | Chave de deduplicação |
| Tipo doc. Fiscal | fiscal_doc_type | accounts_payable | VARCHAR(50) | NF, RPA, Recibo, etc. |
| # doc. Fiscal | fiscal_doc_number | accounts_payable | VARCHAR(50) | Número do documento |
| Descrição | description | accounts_payable | TEXT | |
| Data Evento | event_date | accounts_payable | DATE | Usar para link com contrato |
| Ctr Ref. | contract_id | accounts_payable | FK→contracts | **Chave de link com contratos** |
| Conta (2ª) | account_code_2 | accounts_payable | VARCHAR(50) | Segunda conta (se existir) |
| Cashflow | cashflow_tag | accounts_payable | FK→financial_categories | |
| Cashflow2 | cashflow_tag_2 | accounts_payable | FK→financial_categories | Segunda classificação |
| Caixa | cash_account | accounts_payable | VARCHAR(50) | Conta bancária utilizada |
| Competência | competence_date | accounts_payable | DATE | Mês de competência |
| Meio de Pagto | payment_method | accounts_payable | ENUM | pix, ted, boleto, dinheiro |
| Info Favorecido | payee_info | accounts_payable | TEXT | Dados adicionais do favorecido |
| Obs | notes | accounts_payable | TEXT | Observações livres |

### Mapa de Status — accounts_payable.status

| Excel | Banco |
|---|---|
| Pago | paid |
| Pendente / A pagar | pending |
| Vencido | overdue |
| Cancelado | cancelled |
| Aprovado | approved |

---

## Categorias de Pessoas (people.category)

| Categoria | Quando Usar |
|---|---|
| artist | Artista/DJ — aparece em ARTISTA nos contratos |
| booker | Booker — aparece em BOOKER nos contratos |
| client | Contratante — aparece em Contratante nas AR |
| supplier | Fornecedor — aparece em Contra-parte nas AP |
| employee | Funcionário — despesas administrativas nas AP |
| partner | Parceiro/Agência — campo AGE nos contratos |
| other | Qualquer outro |

---

## Campos Calculados (não existem no Excel, criados no banco)

| Campo | Tabela | Cálculo |
|---|---|---|
| commission_value | contracts | value × commission_rate / 100 |
| balance | accounts_receivable | amount_received - value |
| aging_days | accounts_receivable | CURRENT_DATE - current_due_date |
| balance_payable | accounts_payable | value_due - value_paid |
| is_linked_to_contract | accounts_payable | contract_id IS NOT NULL |
