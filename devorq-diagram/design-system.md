# Design System — Tokens Visuais

Referência canônica de cores, tipografia, espaçamento e estilo. Use para gerar SVG/HTML alinhado ao padrão.

---

## 1. PALETA SEMÂNTICA

Cada cor existe em **3 tons**: `bg` (fundo do card), `border` (borda + texto secundário), `text` (texto primário). Hex testados para AA contrast.

### 🔵 Azul — fluxo principal (início, marcos do happy path)
```
bg:     #DBEAFE   /* fundo do card */
border: #3B82F6   /* borda 2px e número */
text:   #1E3A8A   /* título */
icon:   #1E40AF   /* cor do ícone stroke */
```

### 🟢 Verde — execução / decisão positiva / validação
```
bg:     #D1FAE5
border: #10B981
text:   #064E3B
icon:   #047857
```

### 🟠 Laranja — atenção / detecção de problema / alerta
```
bg:     #FED7AA
border: #F97316
text:   #7C2D12
icon:   #C2410C
```

### 🟣 Roxo — subprocesso encapsulado / container de sub-fluxo
```
bg:     #EDE9FE
border: #8B5CF6
text:   #4C1D95
icon:   #6D28D9
```

### 🔴 Vermelho/Coral — evolução / impacto / transformação
```
bg:     #FECACA
border: #EF4444
text:   #7F1D1D
icon:   #B91C1C
```

### 🟡 Amarelo — registro / lição aprendida / documentação gerada
```
bg:     #FEF3C7
border: #F59E0B
text:   #78350F
icon:   #B45309
```

### 🩵 Ciano — versionamento / metadados / infra de suporte
```
bg:     #CFFAFE
border: #06B6D4
text:   #164E63
icon:   #0E7490
```

### ⚪ Cinza — neutro / lição já existente / nó secundário
```
bg:     #F3F4F6
border: #9CA3AF
text:   #1F2937
icon:   #4B5563
```

---

## 2. TIPOGRAFIA

Stack de fontes (use a primeira disponível):

```css
font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
```

### Hierarquia

| Elemento | Tamanho | Peso | Cor |
|---|---|---|---|
| Título principal do diagrama | `28–32px` | `800` | `#0F172A` |
| Subtítulo/tagline do diagrama | `14–16px` | `400` | `#64748B` |
| Número do nó (badge circular) | `18–22px` | `700` | branco sobre `border` |
| Título do nó | `14–16px` | `700` | cor `text` da paleta |
| Descrição do nó | `11–13px` | `400` | `#374151` |
| Label de conector ("SIM"/"NÃO") | `11–12px` | `700` | cor `border` da paleta |
| Faixa "EM RESUMO" — labels | `10–11px` | `500` | `#475569` |

**Regra:** nunca use mais de 4 tamanhos de fonte em um diagrama. Mais que isso quebra hierarquia.

---

## 3. ESPAÇAMENTO E DIMENSÕES

### Card padrão
```
largura:        220–280px
altura mínima:  90–110px (dependendo da descrição)
padding:        16px
border-radius:  12px
border-width:   2px
```

### Espaçamento entre nós
```
vertical:   60–80px (suficiente para conector reto)
horizontal: 40–60px (entre colunas paralelas)
```

### Container (caixa agrupadora tipo "Systematic Debugging")
```
padding interno:  24px
border-radius:    16px
border-style:     solid 2px
gap entre filhos: 20px
```

### Aside (caixa lateral tipo "Sobre a Skill")
```
largura:          220–260px
border-style:     dashed 2px (diferenciar de container sólido)
posicionamento:   à direita, alinhado verticalmente ao container principal
```

### Faixa "EM RESUMO" (rodapé)
```
altura:           80–100px
border-style:     dashed 2px (#3B82F6)
border-radius:    16px
items: 6–9 ícones+labels equiespaçados
```

---

## 4. CONECTORES (SETAS)

### Tipos
```
RETO:        usado entre nós sequenciais alinhados
COTOVELO:    usado quando há mudança de coluna (90°)
CURVA:       usado em loops de retorno (Bezier suave)
```

### Estilo
```
stroke:       #475569
stroke-width: 2px
arrowhead:    triângulo cheio 8x8px, mesmo stroke
```

### Labels em conectores de decisão
```
posição:        background rounded em cima da linha (não solto)
fundo:         cor da decisão (verde p/ SIM, vermelho p/ NÃO)
cor texto:     branco (#FFF)
tamanho:       9-11px, peso 700
SIM/SUCESSO:   fill #10B981
NÃO/FALHA:     fill #EF4444
```

### Cotovelos — Padrões Comuns

**Cotovelo para voltar ao nó anterior (ramo NÃO):**
```xml
<!-- Caso: diamante em (cx, cy), alvo em x=750, y=690 -->
<!-- Path: right -> 750 -> down -> 690 -> left -> 700 -->
<path d="M {cx+60} {cy} L 750 {cy} L 750 690 L 700 690"
      fill="none" stroke="#475569" stroke-width="2"/>
```

**Cotovelo para entrar em container:**
```xml
<!-- Entrada vertical em container -->
<line x1="450" y1="780" x2="450" y2="820" stroke="#475569" stroke-width="2"/>
```

**Curva de loop (retorno):**
```xml
<!-- Bezier suave para loop de volta -->
<path d="M {startX} {startY} Q {controlX} {controlY} {endX} {endY}"
      fill="none" stroke="#8B5CF6" stroke-width="1.5"/>
```

---

## 4.1 ANTI-PADRÕES DE CONECTORES (NUNCA FAZER)

- ❌ **Path zero-length:** `d="M X Y L X Y"` — linha sem comprimento
- ❌ **Linha duplicada:** duas linhas com mesmas coordenadas — a segunda não faz nada
- ❌ **Label flutuante:** texto sem background, posicionado no ar — usar rect com fill
- ❌ **Linha sem marker:** conector sem `marker-end` perde a ponta de seta
- ❌ **Cotovelo diagonal:** usar apenas 90° (horizontal + vertical)

---

## 5. NÚMERO DO NÓ (BADGE)

Cada card começa com um badge circular com o número de ordem.

```
forma:          círculo 36–42px de diâmetro
cor de fundo:   border-color do papel do card
cor do número:  branco (#FFFFFF)
peso:           700
posição:        canto superior esquerdo do card
                ou destacado fora do card (padrão do diagrama de referência)
```

---

## 6. ÍCONE DENTRO DO CARD

```
tamanho:        32–40px
cor stroke:     icon-color da paleta
posição:        à esquerda do título e descrição (layout horizontal interno)
estilo:         outline (Lucide / Heroicons), peso 1.5–2px
```

Não usar ícones com fill total (parecem botões). Não usar emojis em SVG de alta fidelidade — usar SVG paths.

---

## 7. SOMBRA E ELEVAÇÃO

```css
/* Card padrão */
filter: drop-shadow(0 1px 2px rgba(0,0,0,0.06))
        drop-shadow(0 1px 3px rgba(0,0,0,0.10));

/* Container */
filter: drop-shadow(0 4px 6px rgba(0,0,0,0.05))
        drop-shadow(0 10px 15px rgba(0,0,0,0.10));
```

Sombras sutis. Nunca sombras pesadas — quebram o feel "flat moderno".

---

## 8. DARK MODE (opcional)

Inverta `bg` ↔ `text`, mantenha `border`. Reduza saturação geral em 20%.

```
/* Exemplo Azul dark */
bg:     #1E3A8A   (era #DBEAFE)
border: #60A5FA   (era #3B82F6)
text:   #DBEAFE   (era #1E3A8A)
```

Use dark mode quando o usuário pedir explicitamente OU quando o diagrama for embeddado em docs com tema escuro.

---

## 9. CHECKLIST DE CONFORMIDADE

Antes de entregar:

- [ ] Toda cor está mapeada para um papel semântico (não há cor decorativa)
- [ ] Contraste texto/fundo ≥ 4.5:1 (AA)
- [ ] Hierarquia tipográfica respeita os tamanhos definidos
- [ ] Cards têm border-radius 12px (não 0, não 24px)
- [ ] Números dos nós em badges circulares
- [ ] Conectores com setas direcionais visíveis
- [ ] Labels SIM/NÃO em decisões com cores corretas (verde/vermelho)
- [ ] Containers usam borda sólida, asides usam borda tracejada
- [ ] Sombra sutil em todos os cards (drop-shadow leve)

---

## 10. COMENTÁRIO SOBRE FERRAMENTAS

- **SVG manual:** máximo controle, alinhamento perfeito ao design system. Recomendado.
- **Mermaid:** rápido, mas não suporta aside/faixa nem hex customizado (só classDef). Usar para drafts.
- **Excalidraw:** estilo "hand-drawn" — não recomendado para este design system (visual diferente).
- **Draw.io / diagrams.net:** suporta o design system mas requer arquivo `.drawio` — só se o usuário pedir.
- **D2 / PlantUML:** ferramentas externas — só usar se o usuário pedir explicitamente.
