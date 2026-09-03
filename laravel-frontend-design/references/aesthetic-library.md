# Aesthetic Library — Estilos Visuais & Anti-Patterns

Referência para escolhas estéticas informadas. Cada kit deve ter uma direção
visual clara e intencional — nunca genérica.

---

## 1. Vocabulário de Tons Visuais

### Tons que funcionam bem para Landing Pages (TALL Stack)
| Tom | Características | Quando usar |
|---|---|---|
| **Luxury/Refined** | Espaço negativo generoso, serif elegante, cores escuras com accents gold/copper, sombras suaves | SaaS premium, fintech, consultoria |
| **Bold/Playful** | Cores vibrantes, display sans-serif pesada, border-radius grandes, emojis como ícones | Apps criativos, startups, ferramentas de produtividade |
| **Brutalist/Raw** | Borders grossas, monospace, cores primárias, layouts quebrados, anti-design intencional | Portfólios dev, agências, projetos open-source |
| **Organic/Soft** | Cores pastel, border-radius suaves, ilustrações hand-drawn, efeito blob | Saúde, educação, wellness, sustentabilidade |
| **Editorial** | Grid rígido, tipografia grande como hero, contraste B&W com accent color | Blog premium, conteúdo, jornalismo |
| **Neo-Retro** | Gradientes mesh, fontes display geométricas, glassmorphism, neon glow | Web3, gaming, entretenimento |
| **Industrial** | Mono/sans-serif technical, cores cinza + accent forte, dados visíveis | DevTools, analytics, infraestrutura |

### Tons que funcionam bem para Dashboards (Filament v5)
| Tom | Características |
|---|---|
| **Clean Corporate** | Neutros suaves, primary sóbrio, tipografia clara, shadow-sm |
| **Dark Technical** | Dark mode, accent neon/green, monospace para dados, borders sutis |
| **Warm Admin** | Neutrals quentes (stone/amber base), radius generosos, shadows suaves |
| **Minimal Pro** | Border-only cards, sem shadows, espaçamento generoso, font-weight variations |

## 2. Anti-Patterns — O que NUNCA fazer

### Fontes Proibidas (AI Slop)
- ❌ Inter — overused em 90% de outputs AI
- ❌ Roboto — genérica, sem personalidade
- ❌ Arial — sem caráter
- ❌ Space Grotesk — convergência AI
- ❌ Poppins (como única fonte) — overused

### Fontes Recomendadas (por categoria)
**Sans-Serif Display:**
Satoshi, General Sans, Clash Display, Cabinet Grotesk, Plus Jakarta Sans,
Outfit, Sora, Manrope, Albert Sans, Bricolage Grotesque, Instrument Sans

**Sans-Serif Body:**
DM Sans, Geist, Nunito Sans, Source Sans 3, Figtree, Lexend, Onest

**Serif Display:**
Fraunces, Playfair Display, Lora, Bitter, Spectral, DM Serif Display

**Mono:**
JetBrains Mono, Fira Code, IBM Plex Mono, Geist Mono, Commit Mono

### Esquemas de Cor Proibidos
- ❌ Gradiente roxo-para-azul em fundo branco (o clichê #1 de AI)
- ❌ Azul #3B82F6 como primary sem contexto (Tailwind blue-500 default)
- ❌ Paleta inteiramente Tailwind default sem customização
- ❌ Preto puro (#000) como fundo (usar neutrals dark: #0a0a0a, #0f172a)
- ❌ Branco puro (#fff) como fundo de card sem border/shadow (flat demais)

### Esquemas de Cor Recomendados
- ✅ Primary extraído do DNA da referência com paleta 50-950 gerada
- ✅ Neutral quente ou frio alinhado com o tom (stone vs slate vs zinc)
- ✅ Accent color inesperado que contrasta com o primary
- ✅ Surface colors com sutil tinting do primary (ex: bg com 2% de primary)
- ✅ Dark mode com neutrals verdadeiramente escuros (#0a0a0a-#171717)

### Layout Anti-Patterns
- ❌ Grid 3 colunas simétrico para features (previsível)
- ❌ Hero section com texto centralizado + imagem abaixo (genérico)
- ❌ Card grid sem variação de tamanho/destaque
- ❌ Footer com 4 colunas iguais (sem hierarquia)

### Layout Patterns Premium
- ✅ Bento grid com cards de tamanhos variados
- ✅ Hero com assimetria (texto 60% + visual 40%, ou overlap)
- ✅ Feature grid com item "hero" destacado + items menores
- ✅ Z-pattern flow para landing pages (zig-zag visual)
- ✅ Sticky sections com scroll-triggered reveals

## 3. Paleta Generation Rules

Ao gerar paletas do DNA visual:

1. **Primary**: extrair a cor dominante da referência
2. **Gerar shades 50-950**: usar interpolação HSL, não apenas escurecer/clarear
   - Shades claras (50-200): menos saturação, mais luminosidade
   - Shade central (500): a cor original
   - Shades escuras (700-950): ligeiramente shift de hue para depth
3. **Secondary**: extrair a segunda cor mais presente, OU complementar ao primary
4. **Neutral**: extrair do background/texto. Determinar se é warm (stone/sand) ou cool (slate/zinc)
5. **Accent**: uma cor que aparece em pequenas doses para chamar atenção
6. **Semantic**: success sempre verde, warning amarelo/amber, error vermelho, info azul
   — ajustar a saturação e luminosidade para ser harmônico com o primary

## 4. Tipografia Pairing Rules

1. **Display + Body** devem ter contraste suficiente
   - Serif display + Sans body ✅
   - Geometric sans display + Humanist sans body ✅
   - Duas fontes muito similares ❌
2. **Nunca mais que 3 fontes** (display + body + mono)
3. **Font weights**: usar variação de peso como hierarquia
   - Headers: 700-800
   - Subheaders: 600
   - Body: 400
   - Captions: 400 com opacity reduzida
4. **Letter-spacing**: headers tight (-0.02em a -0.05em), body normal, labels wide (0.05em)

## 5. Shadow Philosophy

| Estilo | Shadow Stack | Quando |
|---|---|---|
| **Soft (luxury)** | Multi-layer diffuse shadows | Cards premium, modals |
| **Sharp (industrial)** | Single-layer, hard offset | Brutalist, editorial |
| **Elevation (material)** | Progressive shadow por z-level | Dashboards, apps |
| **Glow (neon)** | Color-tinted shadow | CTAs, accent elements |
| **None (minimal)** | Border-only separation | Minimal, editorial |

Exemplo de shadow stack premium:
```css
--shadow-card: 0 1px 3px 0 rgb(0 0 0 / 0.04),
               0 1px 2px -1px rgb(0 0 0 / 0.04);
--shadow-card-hover: 0 4px 12px -2px rgb(0 0 0 / 0.08),
                     0 2px 4px -2px rgb(0 0 0 / 0.04);
--shadow-modal: 0 25px 50px -12px rgb(0 0 0 / 0.25),
                0 12px 24px -8px rgb(0 0 0 / 0.1);
```
