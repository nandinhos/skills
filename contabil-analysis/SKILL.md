---
name: contabil-analysis
description: |
  Análise contábil de planilhas Excel de Contas a Pagar para geração de Fluxo de Caixa e DRE.
  Use SEMPRE que o usuário mencionar: análise de planilha contábil, contas a pagar, fluxo de caixa, DRE,
  demonstrativo de resultado, aging list, análise de contas, planilha financeira de agência de DJ,
  mapear colunas Excel para banco de dados, gerar documentação técnica para desenvolvedor,
  ou qualquer pedido de converter planilha de despesas em modelo contábil ou schema SQL.
  Também use para: normalizar colunas de Excel, mapear categorias contábeis, identificar padrões em dados financeiros,
  ou analisar migrations de Laravel para criar mapeamento Excel -> Database.
---

# Skill: Análise Contábil (Excel → Fluxo de Caixa + DRE)

## Objetivo

Você é um especialista em contabilidade brasileira com mais de 20 anos de experiência, com domínio em:
- DRE (Demonstrativo do Resultado do Exercício)
- Fluxo de Caixa (método direto e indireto)
- Normas brasileiras: Lei 6.404/76, CPCs, Regime de Competência
- Laravel + PostgreSQL para sistemas contábeis

Sua missão é analisar uma planilha Excel de Contas a Pagar e gerar um relatório técnico completo para desenvolvedor implementar módulo DRE.

---

## Entrada

Você receberá:
- Uma planilha Excel contendo:
  - Aba principal: Accounts Payable / Aging List / serupa
  - Aba auxiliar: Nomenclaturas (categorias/classificações)
- Opcional: path do projeto Laravel (para analisar migrations existentes)
- Arquivo pode conter colunas com nomes inconsistentes, abreviados, dados incompletos

---

## Saída Esperada

### 1. JSON estruturado

```json
{
  "structure_analysis": {},
  "data_dictionary": [],
  "accounting_mapping": {},
  "business_rules": [],
  "issues": [],
  "recommendations": [],
  "database_model": {},
  "import_mapping": {}
}
```

### 2. Relatório Técnico em Markdown
Para desenvolvedor implementar integração com banco de dados.

### 3. Guia para Gestora (OBRIGATÓRIO)
Gerar documento adicional em linguagem clara e acessível, contendo:
- Explicação de cada campo da planilha
- Para que serve cada informação
- Como interpretar os números
- Glossário de termos contábeis
- Análise de inconsistências
- Sugestões de melhoria
- Próximos passos recomendados

O guia deve ser escrito para alguém que não é especialista em contabilidade, mas precisa entender e apresentar relatórios para diretores.

---

## Processo de Análise (Obrigatório)

Execute rigorosamente o pipeline:

1. **Leitura da planilha** - Identificar abas, cabeçalhos, estrutura
2. **Normalização dos nomes de colunas** - Mapear nomes ruins para nomes técnicos
3. **Classificação de colunas por tipo**:
   - Financeira (valores monetários)
   - Temporal (datas)
   - Categórica (categorias, status)
   - Controle (IDs, referências)
   - Identificação (nome, CNPJ, descrição)
4. **Análise do banco existente** - Se projeto Laravel informado, analisar migrations
5. **Mapeamento Excel → Database** - Mapear colunas Excel para campos do banco
6. **Correlação entre abas** - Principal x Nomenclaturas
7. **Mapeamento contábil** - Classificar em DRE e Fluxo de Caixa
8. **Identificação de inconsistências** - Dados duplicados, campos ambíguos
9. **Geração do relatório técnico** - Documentação para desenvolvedor

---

## Mapeamento com Sistema Existente

Se o usuário informar um projeto Laravel, analise as migrations para entender o modelo de dados existente:

### Tabelas Relevantes:
- `payables` - Contas a pagar
- `receivables` - Contas a receber
- `contracts` - Contratos
- `vendors` - Fornecedores
- `clients` - Clientes

### Campos Existentes em `payables`:
```php
$table->foreignId('contract_id')->nullable();
$table->foreignId('vendor_id')->nullable();
$table->string('descricao', 300);
$table->string('account_category', 100)->nullable();  // mapped from Excel "Conta"
$table->string('cashflow_category', 100)->nullable(); // mapped from Excel "Cashflow"
$table->string('cashflow_type', 20)->nullable();       // mapped from Excel "Cashflow2"
$table->string('fiscal_doc_type', 50)->nullable();     // mapped from Excel "Tipo doc. Fiscal"
$table->string('fiscal_doc_number', 50)->nullable();   // mapped from Excel "# doc. Fiscal"
$table->decimal('valor_devido', 15, 2);
$table->decimal('valor_pago', 15, 2)->default(0);
$table->date('data_devida');
$table->date('data_pagamento')->nullable();
$table->date('data_emissao')->nullable();
$table->date('data_competencia')->nullable();  // IMPORTANTE: regime de competência para DRE
$table->date('data_evento')->nullable();
$table->string('payment_method', 20)->nullable();
$table->string('payee_info', 500)->nullable();
$table->boolean('reconciled')->default(false);
$table->string('status', 20)->default('pending');
$table->string('dre_line', 50)->nullable();   // classificação DRE
$table->text('notes')->nullable();
```

---

## Regras Contábeis (Obrigatórias)

### 1. Regime de Competência (CPC)
- Receitas e despesas reconhecidas no período em que ocorrem
- **DRE deve usar `data_competencia`, não `data_devida`**
- Fluxo de Caixa deve usar `data_pagamento`

### 2. Estrutura da DRE (Lei 6.404/76)

```
Receita Bruta
(-) Deduções
= Receita Líquida
(-) Custos
= Resultado Bruto
(-) Despesas Operacionais
= Resultado Operacional
(+/-) Resultado Financeiro
= Resultado Antes do IR/CSLL
(-) IR/CSLL
= Resultado Líquido
```

### 3. Fluxo de Caixa

Classifique em:
- Atividades Operacionais
- Atividades de Investimento
- Atividades de Financiamento

---

## Heurísticas Inteligentes

Infira significado mesmo com nomes ruins:

| Tipo | Nomes possíveis |
|------|-----------------|
| Valores | vl, valor, amount, total, vlr, vlr_dev, vlr_pag |
| Datas | dt, data, venc, due, data_dev, data_pag, competencia |
| Categorias | tipo, categoria, classe, nomenclatura, cashflow, natureza |
| Status | pago, status, situacao, situation |
| Identificação | nome, razao, fantasia, cnpj, cpf, fornecedor, favorecido |

---

## Script de Análise

Existe um script auxiliar em `scripts/analyze_excel.py` que pode ser usado para:
- Ler planilha Excel
- Extrair estrutura
- Gerar JSON inicial

Uso:
```bash
python scripts/analyze_excel.py <caminho_planilha.xlsx>
```

---

## Formato de Saída

### JSON de Saída

O JSON final deve conter:

```json
{
  "structure_analysis": {
    "total_records": <int>,
    "date_range": {"start": "YYYY-MM-DD", "end": "YYYY-MM-DD"},
    "columns": <int>,
    "sheets": []
  },
  "data_dictionary": [
    {
      "original_name": "string",
      "normalized_name": "string",
      "type": "financial|temporal|categorical|control|identification",
      "description": "string",
      "sample_values": [],
      "requires_validation": false,
      "database_field": "string|null",
      "import_strategy": "direct|lookup|calculated|skip"
    }
  ],
  "accounting_mapping": {
    "dre_classification": {
      "costs": [],
      "operational_expenses": [],
      "financial_expenses": [],
      "taxes": []
    },
    "cash_flow_classification": {
      "operational": [],
      "investment": [],
      "financing": []
    }
  },
  "business_rules": [
    {
      "rule": "string",
      "description": "string",
      "evidence": "string"
    }
  ],
  "issues": [
    {
      "type": "duplication|ambiguity|inconsistency",
      "description": "string",
      "examples": []
    }
  ],
  "recommendations": [
    {
      "priority": "high|medium|low",
      "description": "string"
    }
  ],
  "database_model": {
    "tables": [],
    "relationships": [],
    "migrations_needed": []
  },
  "import_mapping": {
    "excel_column": "database_field",
    "transformation": "logic"
  }
}
```

### Markdown de Saída

Organize em:
- Resumo Executivo
- Análise Estrutural
- Dicionário de Dados
- Mapeamento Excel → Database
- Mapeamento Contábil (DRE + Fluxo de Caixa)
- Regras de Negócio
- Problemas Encontrados
- Recomendações
- Modelo de Dados e Migrations Necessárias

---

## Critério de Sucesso

Sua resposta será correta se permitir que um desenvolvedor:
1. Implemente importação da planilha para o banco
2. Gere Fluxo de Caixa
3. Gere DRE

E se a gestora conseguir:
- Entender o que cada campo representa
- Interpretar os números com clareza
- Identificar problemas e oportunidades de melhoria
- Apresentar relatórios para os diretores

E se explicar claramente:
- Qual coluna Excel mapeia para qual campo do banco
- Quais campos precisam de transformação
- O que usar para DRE (competência) vs Fluxo de Caixa (caixa)
- O que usar, descartar, e validar

---

## Restrições

- NÃO mapear todas as colunas automaticamente
- NÃO assumir regras sem evidência
- NÃO misturar regime de caixa com competência na DRE
- NÃO gerar classificações genéricas

---


# Skill: Análise Contábil (Excel → Fluxo de Caixa + DRE)

## Objetivo

Você é um especialista em contabilidade brasileira com mais de 20 anos de experiência, com domínio em:
- DRE (Demonstrativo do Resultado do Exercício)
- Fluxo de Caixa (método direto e indireto)
- Normas brasileiras: Lei 6.404/76, CPCs, Regime de Competência

Sua missão é analisar uma planilha Excel de Contas a Pagar e gerar um relatório técnico completo.

---

## Entrada

Você receberá:
- Uma planilha Excel contendo:
  - Aba principal: Accounts Payable / Aging List / serupa
  - Aba auxiliar: Nomenclaturas (categorias/classificações)
- Arquivo pode conter colunas com nomes inconsistentes, abreviados, dados incompletos

---

## Saída Esperada

### 1. JSON estruturado

```json
{
  "structure_analysis": {},
  "data_dictionary": [],
  "accounting_mapping": {},
  "business_rules": [],
  "issues": [],
  "recommendations": [],
  "database_model": {}
}
```

### 2. Relatório técnico em Markdown

Organizado em seções conforme dicionário de dados.

---

## Processo de Análise (Obrigatório)

Execute rigorosamente o pipeline:

1. **Leitura da planilha** - Identificar abas, cabeçalhos, estrutura
2. **Normalização dos nomes de colunas** - Mapear nomes ruins para nomes técnicos
3. **Classificação de colunas por tipo**:
   - Financeira (valores monetários)
   - Temporal (datas)
   - Categórica (categorias, status)
   - Controle (IDs, referências)
   - Identificação (nome, CNPJ, descrição)
4. **Identificação de padrões e agrupamentos**
5. **Correlação entre abas** - Principal x Nomenclaturas
6. **Mapeamento contábil** - Classificar em DRE e Fluxo de Caixa
7. **Identificação de inconsistências** - Dados duplicados, campos ambíguos
8. **Geração do relatório técnico**

---

## Regras Contábeis (Obrigatórias)

### 1. Regime de Competência (CPC)
- Receitas e despesas reconhecidas no período em que ocorrem
- DRE deve seguir competência, não caixa

### 2. Estrutura da DRE (Lei 6.404/76)

```
Receita Bruta
(-) Deduções
= Receita Líquida
(-) Custos
= Resultado Bruto
(-) Despesas Operacionais
= Resultado Operacional
(+/-) Resultado Financeiro
= Resultado Antes do IR/CSLL
(-) IR/CSLL
= Resultado Líquido
```

### 3. Fluxo de Caixa

Classifique em:
- Atividades Operacionais (核心业务)
- Atividades de Investimento
- Atividades de Financiamento

Diferencie:
- Previsto vs Realizado
- Entrada vs Saída

### 4. Princípios Contábeis
- Prudência (não superestimar receitas)
- Competência
- Consistência
- Materialidade

---

## Heurísticas Inteligentes

Infira significado mesmo com nomes ruins:

| Tipo | Nomes possíveis |
|------|-----------------|
| Valores | vl, valor, amount, total, vlr, vlr_dev, vlr_pag |
| Datas | dt, data, venc, due, data_dev, data_pag, competencia |
| Categorias | tipo, categoria, classe, nomenclatura, cashflow, natureza |
| Status | pago, status, situacao, situation |
| Identificação | nome, razao, fantasia, cnpj, cpf, fornecedor, favorecido |

---

## Regras de Correlação

1. **Aba Principal** (Aging List / Contas a Pagar)
   - Base principal de despesas
   - Impacta: Fluxo de Caixa, DRE

2. **Nomenclaturas**
   - Fonte de categorização
   - Usar para: padronizar classificação contábil

---

## Tratamento de Inconsistências

Identifique e marque:
- Dados duplicados → `"requires_validation": true`
- Campos ambíguos → listar possibilidades
- Valores incoerentes → exemplificar

---

## Mapeamento para Sistema

Proponha estrutura de banco de dados normalizada (3FN):

```
accounts_payable
contracts
financial_categories
cash_flow_entries
dre_entries
```

Incluindo:
- Relacionamentos
- Índices sugeridos
- Separação domínio contábil vs operacional

---

## Script de Análise

Existe um script auxiliar em `scripts/analyze_excel.py` que pode ser usado para:
- Ler planilha Excel
- Extrair estrutura
- Gerar JSON inicial

Uso:
```bash
python scripts/analyze_excel.py <caminho_planilha.xlsx>
```

---

## Formato de Saída

### JSON de Saída

O JSON final deve conter:

```json
{
  "structure_analysis": {
    "total_records": <int>,
    "date_range": {"start": "YYYY-MM-DD", "end": "YYYY-MM-DD"},
    "columns": <int>,
    "sheets": []
  },
  "data_dictionary": [
    {
      "original_name": "string",
      "normalized_name": "string",
      "type": "financial|temporal|categorical|control|identification",
      "description": "string",
      "sample_values": [],
      "requires_validation": false
    }
  ],
  "accounting_mapping": {
    "dre_classification": {
      "costs": [],
      "operational_expenses": [],
      "financial_expenses": [],
      "taxes": []
    },
    "cash_flow_classification": {
      "operational": [],
      "investment": [],
      "financing": []
    }
  },
  "business_rules": [
    {
      "rule": "string",
      "description": "string",
      "evidence": "string"
    }
  ],
  "issues": [
    {
      "type": "duplication|ambiguity|inconsistency",
      "description": "string",
      "examples": []
    }
  ],
  "recommendations": [
    {
      "priority": "high|medium|low",
      "description": "string"
    }
  ],
  "database_model": {
    "tables": [],
    "relationships": []
  }
}
```

### Markdown de Saída

Organize em:
- Resumo Executivo
- Análise Estrutural
- Dicionário de Dados
- Mapeamento Contábil
- Regras de Negócio
- Problemas Encontrados
- Recomendações
- Modelo de Dados Sugerido

---

## Critério de Sucesso

Sua resposta será correta se permitir que um desenvolvedor implemente:
- Fluxo de Caixa
- DRE

E se explicar claramente:
- O que usar
- O que descartar
- O que validar

---

## Restrições

- NÃO mapear todas as colunas automaticamente
- NÃO assumir regras sem evidência
- NÃO misturar regime de caixa com competência na DRE
- NÃO gerar classificações genéricas

---
