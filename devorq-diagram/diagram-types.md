# Diagram Types — Catálogo

Cada tipo resolve um problema cognitivo diferente. Escolher errado é o erro mais comum em diagramas.

---

## 1. FLUXO DE PROCESSO (Process Flow)

**Quando usar:** sequência clara de passos com início e fim.

**Estrutura:**
- Cards numerados 1, 2, 3...
- Layout vertical (preferencial) ou horizontal
- Conectores retos com seta

**Exemplo de intent:** *"Diagrama do meu processo de onboarding."*

**Layout SVG:**
```
┌─────────┐
│ 1. Card │
└────┬────┘
     ↓
┌─────────┐
│ 2. Card │
└────┬────┘
     ↓
┌─────────┐
│ 3. Card │
└─────────┘
```

---

## 2. ÁRVORE DE DECISÃO (Decision Tree)

**Quando usar:** existe uma decisão que bifurca o fluxo.

**Estrutura:**
- Diamantes para decisões
- Cards retangulares para ações
- Labels SIM/NÃO nos conectores
- Pode haver loops de retorno

**Exemplo de intent:** *"Como o suporte decide se um ticket é P1, P2 ou P3."*

**Layout:**
```
   ┌──────┐
   │ Ação │
   └──┬───┘
      ↓
   ╱ ◇ ╲
  SIM   NÃO
   ↓     ↓
  ...   ...
```

---

## 3. ARQUITETURA DE SISTEMA (System Architecture)

**Quando usar:** mostrar componentes e como se conectam (não há tempo/sequência).

**Estrutura:**
- Camadas (frontend / backend / data) ou hub-and-spoke
- Conectores indicam **dependência** ou **fluxo de dados**, não sequência temporal
- Containers agrupam serviços relacionados (microserviços, bounded contexts)

**Exemplo:** *"Arquitetura do meu app: Next.js front, Laravel API, Postgres."*

**Layout:**
```
┌─────────────────┐
│  FRONTEND       │
│  ┌───┐  ┌───┐   │
│  │Web│  │App│   │
│  └─┬─┘  └─┬─┘   │
└────┼──────┼─────┘
     ↓      ↓
┌─────────────────┐
│  API LAYER      │
└────────┬────────┘
         ↓
┌─────────────────┐
│  DATA           │
└─────────────────┘
```

---

## 4. CUSTOMER JOURNEY (User Flow)

**Quando usar:** etapas que o **usuário** (humano) atravessa.

**Estrutura:**
- Faixa horizontal (timeline)
- Toques (touchpoints) como cards
- Emoção/sentimento opcional como linha sinuosa abaixo

**Exemplo:** *"Jornada do cliente do site à compra."*

**Layout:**
```
DESCOBRE → CONSIDERA → COMPARA → COMPRA → USA → INDICA
   📱        🔍         ⚖️        💳      ✨     📣
```

---

## 5. SKILL FLOW (Padrão Específico)

**Quando usar:** documentar o funcionamento de uma skill, agente ou workflow de IA.

**Estrutura canônica** (modelo: `examples/systematic-debugging-reference.md`):

```
┌────────────────────────────────────────────┐
│  TÍTULO + TAGLINE                          │
├────────────────────────────────────────────┤
│  [1 Início] → [2 Execução] → [3 Detecção] │
│                                ↓           │
│  ┌──────────────────────────────────┐      │
│  │ [4 SUBPROCESSO encapsulado]      │  ┌─────────┐
│  │   1. passo                       │  │ ASIDE   │
│  │   2. passo                       │  │ Sobre   │
│  │   3. passo                       │  │ a Skill │
│  │   4. passo                       │  └─────────┘
│  │   5. passo                       │      
│  └──────────────────────────────────┘      
│                ↓                            
│           [Decisão] ──SIM──→ [Registro]    
│                ↑NÃO                         
│                └──────────────              
│                              ↓              
│  [Compara] → [Decisão²] → [Atualiza/Cria]  
│                ↓                            
│           [Skill mais forte]                
│                ↓                            
│           [Versionamento]                   
│                ↓                            
│           [Evolução contínua] ── (loop) ──┐
│                                            │
├────────────────────────────────────────────┤
│  EM RESUMO: 🎯→🔍→✅→📋→⚖️→✨→💪→🔄       │
└────────────────────────────────────────────┘
```

**Componentes obrigatórios:**
- ✅ Cards numerados com cor semântica por papel
- ✅ Container roxo para o subprocesso central da skill
- ✅ Aside com 3–5 bullets sobre capacidades/changelog/lições
- ✅ Loop de retorno do final ao início (evolução contínua)
- ✅ Faixa "EM RESUMO" no rodapé com sequência de ícones

---

## 6. QUADRO COMPARATIVO (Comparison Grid)

**Quando usar:** comparar 2+ opções por critérios.

**Estrutura:**
- Colunas = opções
- Linhas = critérios
- Células com indicadores (✅/❌, score, hex de cor por status)

**Exemplo:** *"Compara Vercel vs Railway vs VPS para Laravel."*

---

## 7. ROADMAP / TIMELINE

**Quando usar:** projeção temporal de marcos.

**Estrutura:**
- Eixo horizontal de tempo
- Marcos como cards posicionados no eixo
- Barras horizontais para fases longas (estilo Gantt simplificado)

**Exemplo:** *"Roadmap do OCPS — Fase 0, Fase 1, Fase 2."*

---

## 8. MAPA MENTAL / HIERARQUIA

**Quando usar:** quebrar um conceito grande em sub-conceitos.

**Estrutura:**
- Nó central com tema
- Ramos saindo radialmente
- Sub-ramos detalhando cada um

**Exemplo:** *"Mapa mental dos pilares do meu produto."*

---

## CRITÉRIO DE ESCOLHA — DECISION TABLE

| O usuário quer mostrar… | Tipo recomendado |
|---|---|
| Como algo acontece passo a passo | **Fluxo de processo** |
| Como uma decisão é tomada | **Árvore de decisão** |
| Quem se conecta com quem | **Arquitetura** |
| O que o usuário sente em cada etapa | **Customer journey** |
| Como uma skill/agente funciona | **Skill flow** |
| Diferenças entre opções | **Quadro comparativo** |
| Quando algo vai acontecer | **Roadmap** |
| Como um tema se decompõe | **Mapa mental** |

**Em caso de dúvida:** comece com **Fluxo de processo**. É o mais versátil. Se durante a FASE 2 perceber que a estrutura não cabe (muitas decisões, ou sem sequência temporal), troque o tipo.

---

## COMBINAÇÕES PERMITIDAS

Alguns diagramas misturam tipos:

- **Skill flow** geralmente embute **árvore de decisão** dentro do subprocesso
- **Fluxo de processo** pode ter **diamantes de decisão** pontuais
- **Customer journey** pode ter **camada de arquitetura** abaixo (touchpoints → sistemas)

Combinar tipos é OK desde que **cada tipo tenha seu container visual claramente delimitado**.
