---
name: ddd-deep-domain
description: >
  Motor agnóstico de exploração e modelagem profunda de domínio (Domain-Driven Design).
  Guia a descoberta do modelo mental, linguagem ubíqua, bounded contexts, agregados e invariantes
  ANTES de escrever código ou especificações. Alimenta diretamente o GEARS SPEC.md
  e gera o domain-model.json com validação determinística RFC 2119.
version: 2.0.0
author: Fernando Dos Santos (Nando)
license: MIT
compatibility:
  - Antigravity CLI (agy)
  - Beer and Code Harness (SPEC.md / GEARS)
  - CLEARER Engineering Harness (ceh-architect)
  - Claude Code
  - DeepSeek Harness (DSH)
  - Hermes Agent
---

# DDD Deep Domain v2.0
### Motor Agnóstico de Modelagem de Negócio & Extração de Invariantes

> **Princípio Central:** "O sistema será robusto porque o modelo mental do negócio está correto, não porque as pastas estão no lugar certo."  
> Primeiro entenda o domínio com quem dita as regras; a arquitetura do código se tornará consequência natural.

---

## 1. Princípios Inegociáveis (RFC 2119 & Ponytail Mode)

1. **Linguagem do Negócio (DEVE):** Toda discussão, entidade e invariante DEVE usar a linguagem ubíqua do especialista de domínio. É terminantemente proibido modelar entidades a partir de nomes de tabelas, frameworks ou termos de infraestrutura (ex: `DataModel`, `Manager`, `EntityHandler`).
2. **Entender Muito, Modelar o Mínimo (DEVE):** Siga a parcimônia do *Ponytail Mode*. Capture apenas as regras e invariantes que realmente governam o negócio. Não crie abstrações "para o futuro" ou hierarquias especulativas.
3. **Invariantes Hard (DEVE):** Toda entidade ou agregado DEVE explicitar o que NUNCA pode acontecer no negócio (ex: "Pedido sem item não existe", "Estoque não pode ficar negativo").
4. **Anti-Teatro de DDD (NÃO DEVE):**
   - NÃO DEVE criar *Value Objects* que apenas encapsulam uma string sem validação ou comportamento.
   - NÃO DEVE criar *Repositories* ou *Interfaces* genéricas para cada tabela sem necessidade real de fronteira de persistência.
   - NÃO DEVE criar modelos anêmicos (40 getters/setters e zero regras de negócio).
5. **Gates Bloqueantes (BLOQUEADO SE):** Nenhum passo de implementação ou especificação técnica de código deve começar se o modelo mental contiver ambiguidades não resolvidas.

---

## 2. Quando Ativar

Ative esta skill diante de:
- Inicialização de novo projeto, sistema ou módulo core.
- Planejamento de feature complexa com múltiplos estados ou regras de negócio críticas.
- Quando o time disser "as pastas estão certas, mas ninguém entende as regras do sistema".
- Gatilhos de intenção: `domínio`, `DDD`, `modelagem`, `entidade`, `entidades`, `contexto delimitado`, `bounded context`, `invariante`, `regras do negócio`, `domain model`.

---

## 3. O Fluxo em 5 Gates Bloqueantes

```text
[INTENÇÃO / FEATURE]
         │
         ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 0: LINGUAGEM UBÍQUA & COMPORTAMENTO REAL          │
 │ → Perguntas certas ao especialista; exemplos concretos  │
 └───────────────────────┬────────────────────────────────┘
                         ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 1: MAPEAMENTO DE ENTIDADES, VOs E AGREGADOS       │
 │ → Identidade vs Atributos; Raízes de Agregação         │
 └───────────────────────┬────────────────────────────────┘
                         ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 2: BOUNDED CONTEXTS & CONTRATOS DE TRANSIÇÃO      │
 │ → Onde os termos mudam de significado entre áreas     │
 └───────────────────────┬────────────────────────────────┘
                         ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 3: INVARIANTES & HARD RULES                       │
 │ → Condições inegociáveis que o sistema não viola nunca │
 └───────────────────────┬────────────────────────────────┘
                         ▼
 ┌────────────────────────────────────────────────────────┐
 │ GATE 4: CONTRATO FORMAL (domain-model.json & GEARS)    │
 │ → Geração de artefatos auditáveis e saída pronta       │
 └────────────────────────────────────────────────────────┘
```

---

### GATE 0: Linguagem Ubíqua & Comportamento Real
**Objetivo:** Capturar o modelo mental com quem conhece o negócio.

**Perguntas Obrigatórias:**
1. *"Pode me dar um exemplo real de ponta a ponta de como uma [Entidade] nasce e morre no dia a dia?"*
2. *"Quando esse processo dá errado? Qual é a pior falha que pode acontecer?"*
3. *"Qual é o termo exato que a operação usa para se referir a isso?"*
4. *"Existe algum termo que parece a mesma coisa, mas significa algo diferente dependendo de quem fala?"*

**BLOQUEADO SE:** A resposta começar com "é uma tabela no banco com campos X, Y e Z". Exija o processo de negócio real.

---

### GATE 1: Mapeamento de Entidades, Value Objects e Agregados
**Objetivo:** Distinguir claramente o que tem identidade do que é apenas valor.

- **Entidade:** Possui identidade única que persiste ao longo do tempo (ex: `Pedido`, `Cliente`, `Contrato`). Seus atributos mudam, mas o ID é imutável.
- **Value Object (VO):** Definido unicamente pelos seus atributos, imutável e auto-validado (ex: `Dinheiro`, `Endereco`, `CPF`, `Email`, `FaixaSalarial`). Dois VOs com atributos idênticos são indistinguíveis.
- **Agregado (Aggregate Root):** Conjunto coeso de entidades e VOs governado por uma raiz única. Qualquer alteração de estado interna DEVE passar pela raiz para garantir consistência transacional (ex: `Pedido` governa `ItemPedido`).

**BLOQUEADO SE:** Toda entidade for tratada como raiz independente de agregação, gerando acoplamento direto de persistência sem invariantes.

---

### GATE 2: Bounded Contexts (Contextos Delimitados)
**Objetivo:** Isolar o significado dos termos para evitar monólitos conceituais acoplados.

Um mesmo termo no mundo real frequentemente representa conceitos distintos em contextos diferentes:
```text
Contexto de VENDAS:               Contexto de LOGÍSTICA:
Pedido                            Pedido
├── Itens comprados               ├── Volume e peso cúbico
├── Total pago e descontos        ├── Rastreio e transportadora
└── Dados de cobrança             └── Janela e endereço de entrega
```

**Diretriz:**
- Nomeie o Bounded Context explicitamente.
- Liste quais entidades pertencem a ele.
- Se houver comunicação entre contextos, defina o contrato de transição ou camada anti-corrupção (ACL / DTO de fronteira).

**BLOQUEADO SE:** Uma entidade central acumular mais de 30 campos de áreas e departamentos completamente não relacionados.

---

### GATE 3: Invariantes & Hard Rules
**Objetivo:** Documentar as verdades matemáticas e operacionais que o código NUNCA pode violar.

Exemplos de Invariantes:
- `INV-01`: Um `Pedido` só pode ser cancelado se o status atual for `AguardandoPagamento` ou `Pago`. Se já estiver `EmTransporte`, o cancelamento via fluxo padrão é impossível.
- `INV-02`: O saldo de uma conta corrente nunca pode ficar negativo sem que o limite de cheque especial contratado cubra a diferença.

**BLOQUEADO SE:** Não houver pelo menos 2 invariantes explícitas documentadas para cada agregado principal.

---

### GATE 4: Contratos Formais de Saída

Ao concluir a exploração, a skill DEVE emitir dois formatos canônicos:

#### 1. Formato JSON: `domain-model.json`
```json
{
  "$schema": "domain-model-v2",
  "project": "nome-do-projeto",
  "generated_at": "2026-09-03T02:40:00Z",
  "bounded_contexts": [
    {
      "name": "Vendas",
      "description": "Ciclo de aquisição e checkout",
      "aggregates": [
        {
          "root": "Pedido",
          "entities": ["ItemPedido"],
          "value_objects": ["Dinheiro", "CupomDesconto"],
          "invariants": [
            "Pedido sem itens não pode ser submetido",
            "Desconto não pode exceder o valor total do pedido"
          ]
        }
      ]
    }
  ],
  "global_invariants": [
    "Clientes suspensos por inadimplência não podem gerar novos pedidos"
  ],
  "confidence": "high"
}
```

#### 2. Formato Markdown para integração no `SPEC.md` (GEARS / Beer and Code):
```markdown
## Modelo de Domínio (DDD)

### Bounded Context: [Nome do Contexto]
- **Agregado Raiz:** `[Nome]`
- **Entidades Internas:** `[Lista]`
- **Value Objects:** `[Lista]`
- **Invariantes Inegociáveis:**
  1. [Regra 1]
  2. [Regra 2]
- **Linguagem Ubíqua:**
  - `[Termo 1]`: [Significado exato no negócio]
  - `[Termo 2]`: [Significado exato no negócio]
```

---

## 4. Validação Determinística

Para validar se um `SPEC.md` possui um modelo de domínio substantivo (e não apenas uma lista de rotas CRUD):

```bash
# Execução direta via bash
bash ~/.gemini/config/skills/ddd-deep-domain/scripts/ddd-validate-spec.sh [caminho/para/SPEC.md]
```

Critérios do validador:
- Presença de entidades ou agregados nomeados.
- Presença de bounded contexts ou demarcação de escopo.
- Presença explícita de regras de negócio / invariantes.
- Rejeição de CRUDs vazios que fingem ser modelo de domínio.
