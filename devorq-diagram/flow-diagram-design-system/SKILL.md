# 🧠 📦 SKILL: Flow Diagram Design System (FDDS)

---

## 🆔 Identificação

```yaml
name: flow-diagram-design-system
alias: FDDS
version: 1.0.0
type: visual-architecture
owner: you
```

---

## 🎯 Objetivo

Padronizar a criação de diagramas de fluxo com:

* Estrutura consistente
* Identidade visual única
* Clareza cognitiva
* Adaptabilidade por domínio
* Evolução contínua via versionamento

---

## 🧩 Princípios Fundamentais

1. **Separação de camadas**

   * Estrutura (fixa)
   * Layout (quase fixo)
   * Tema (variável)

2. **Cognitivo primeiro, estética depois**

3. **Menos texto, mais semântica**

4. **Todo fluxo deve ensinar algo**

5. **Todo fluxo deve poder evoluir (loop)**

---

## 🏗️ Estrutura Base Obrigatória

Todo diagrama DEVE seguir:

```text
INÍCIO
  ↓
EXECUÇÃO
  ↓
DETECÇÃO / CONDIÇÃO
  ↓
SUBPROCESSO (opcional)
  ↓
VALIDAÇÃO (resolvido?)
  ↓
REGISTRO
  ↓
COMPARAÇÃO
  ↓
DECISÃO (novo ou existente)
  ↓
ATUALIZAÇÃO
  ↓
VERSIONAMENTO
  ↓
LOOP CONTÍNUO
```

---

## 🧱 Tipos de Blocos (whitelist)

```yaml
blocks:
  process:
    description: ação executável
    formato: card
  decision:
    description: bifurcação lógica
    formato: losango
  subprocess:
    description: fluxo encapsulado
    formato: container
  register:
    description: persistência de informação
    formato: card com ícone
  evolution:
    description: melhoria contínua
    formato: destaque visual
```

---

## 🎨 Design System (OBRIGATÓRIO)

### 🎯 Layout

* Fluxo principal: vertical
* Decisões: lateral (sim/não)
* Subprocessos: blocos isolados
* Loop: sempre visível

---

### 🎨 Paleta Semântica

```yaml
colors:
  primary: azul (fluxo principal)
  subprocess: roxo (análise / debug)
  warning: laranja (problema)
  success: verde (resolução)
  evolution: vermelho (mudança/impacto)
```

---

### 🧩 Componentes

Todo bloco deve conter:

* Ícone (obrigatório)
* Título curto
* Descrição (máx 2 linhas)

---

### ✍️ Regras de escrita

```yaml
rules:
  - iniciar com verbo
  - máximo 2 linhas
  - evitar explicação longa
  - linguagem objetiva
  - sem ambiguidade
```

---

## 🔁 Subprocesso Padrão (Template reutilizável)

```text
1. Isolar problema
2. Identificar causa raiz
3. Consultar contexto
4. Validar documentação oficial
5. Testar solução
```

👉 Pode ser adaptado por domínio, mas estrutura é fixa

---

## 🧠 Modo de Execução da Skill

Quando ativada, o agente deve:

---

### 1. Interpretar contexto

```yaml
input:
  tema: obrigatório
  objetivo: obrigatório
  complexidade: opcional (baixa/media/alta)
```

---

### 2. Mapear fluxo lógico

* Identificar início
* Identificar execução
* Identificar pontos de decisão
* Identificar loops
* Identificar aprendizados

---

### 3. Aplicar estrutura FDDS

* Converter fluxo → padrão obrigatório
* Encapsular subprocessos
* Inserir decisões explícitas

---

### 4. Aplicar design system

* Cores semânticas
* Ícones coerentes com tema
* Cards padronizados

---

### 5. Gerar saída

Formatos aceitos:

```yaml
output:
  - markdown estruturado
  - mermaid
  - instrução para draw.io
  - instrução para figma
  - imagem (quando aplicável)
```

---

## 🧪 Validação (CHECKLIST obrigatório)

Antes de finalizar:

```yaml
validation:
  - fluxo está vertical? ✔
  - decisões estão explícitas? ✔
  - existe loop de melhoria? ✔
  - há separação visual de subprocesso? ✔
  - cada bloco tem no máximo 2 linhas? ✔
  - cores seguem padrão semântico? ✔
  - leitura está rápida (scan)? ✔
```

Se qualquer item falhar → REFAZER

---

## 🧠 Integração com Knowledge System

Após gerar um diagrama:

---

### 1. Registrar lição aprendida

```yaml
lesson:
  tema:
  problema:
  solução:
  padrão aplicado:
```

---

### 2. Comparar com base existente

* Já existe padrão semelhante?
* Pode virar template?

---

### 3. Evoluir skill

Se aplicável:

```yaml
update:
  version: +0.1.0
  change: melhoria visual ou estrutural
```

---

## 🔄 Versionamento

```yaml
versioning:
  strategy: semantic
  pattern: MAJOR.MINOR.PATCH

rules:
  - nova estrutura → MAJOR
  - melhoria visual → MINOR
  - ajuste pequeno → PATCH
```

---

## 🧬 Changelog inicial

```yaml
v1.0.0:
  - criação da estrutura base
  - definição do design system
  - definição de regras cognitivas
  - integração com aprendizado contínuo
```

---

## 🚀 Prompt padrão para ativação

Use isso no seu orquestrador:

```
Ative a skill FDDS (Flow Diagram Design System).

Crie um diagrama seguindo rigorosamente:

- Estrutura vertical padrão
- Decisões explícitas (sim/não)
- Subprocessos encapsulados
- Loop de melhoria contínua
- Cards com ícone + título + descrição curta
- Cores semânticas

Tema: [definir]
Objetivo: [definir]
Saída: [mermaid | markdown | visual]
```

---

## 📁 Arquivos relacionados

* `diagram-architect/SKILL.md` - Skill de arquitetura de diagramas
* `design-system.md` - Sistema de design visual
* `icon-library.md` - Catálogo de ícones SVG

---

## 🎯 Checklist de Aplicação

```yaml
apply_when:
  - criar diagrama de fluxo
  - documentar processo
  - visualisar workflow
  - planejar arquitetura
  - ensinar processo

do_not_apply_when:
  - análise de código estático
  - debugging point-in-time
  - documentação de API
  - diagramas de classe/entidade
```

---

## 🔧 Workflow de Execução

```mermaid
graph TD
    A[Receber tema] --> B[Mapear fluxo lógico]
    B --> C[Aplicar estrutura FDDS]
    C --> D[Aplicar design system]
    D --> E[Gerar saída]
    E --> F{Validação}
    F -->|Falha| C
    F -->|Sucesso| G[Registrar lição]
    G --> H[Possível evolução da skill]
```

---

## 📌 Notas de Implementação

1. **SVG Output**: Quando gerar SVG, usar:
   - Filtros de sombra sutis (`flood-opacity: 0.06-0.08`)
   - Grid de 8px para espaçamento
   - Cores semânticas da paleta
   - Ícones como círculos com número/letra
   - Diamantes para decisões
   - Cards com cantos arredondados (`rx="8"`)

2. **Mermaid Output**: Quando gerar Mermaid:
   - Usar `graph TD` para fluxo top-down
   - Usar `菱形` para decisões (quando suportado)
   - Manter labels curtos

3. **Markdown Output**: Para documentação:
   - Usar blocos de código com язык=mermaid
   - Incluir legenda de cores
   - Adicionar checklist de validação
