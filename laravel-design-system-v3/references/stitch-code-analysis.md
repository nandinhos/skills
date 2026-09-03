# Analisando o código HTML/CSS retornado pelo MCP Stitch

O Google Stitch retorna código HTML + CSS para cada tela. Esta referência
documenta os padrões esperados e como extrair informações de design deles.

---

## O que o Stitch retorna por tela

```json
{
  "screen_id": "4dca323b27e94ee99400661177c61e5b",
  "screen_name": "Gestão de Clientes (CRM)",
  "html": "<div class=\"screen\">...</div>",
  "css": ":root { --color-primary: #0ea5e9; } .screen { ... }",
  "preview_url": "https://storage.googleapis.com/..."
}
```

---

## Como salvar os dados de cada tela

Quando o MCP Stitch retornar os dados, salvar em:

```
/tmp/ds-work-<ts>/screens/<screen_name_slug>/
├── index.html   ← HTML da tela
├── styles.css   ← CSS da tela
└── preview.png  ← Imagem de preview (opcional, via curl -L)
```

Código para slug do nome:
```python
import re
slug = re.sub(r'[^a-z0-9]+', '-', screen_name.lower()).strip('-')
```

---

## Padrões CSS gerados pelo Stitch

### Variáveis CSS (design tokens)
O Stitch frequentemente gera tokens como variáveis CSS em `:root`:

```css
:root {
  /* Cores primárias */
  --color-primary-50:  #f0f9ff;
  --color-primary-500: #0ea5e9;
  --color-primary-900: #0c4a6e;

  /* Tipografia */
  --font-family-sans: 'Inter', sans-serif;
  --font-size-sm:     0.875rem;
  --font-size-base:   1rem;

  /* Espaçamento */
  --spacing-4:  1rem;
  --spacing-8:  2rem;

  /* Border radius */
  --radius-md:  0.375rem;
  --radius-lg:  0.5rem;

  /* Sombras */
  --shadow-card: 0 1px 3px 0 rgb(0 0 0 / 0.1);
}
```

### Padrão de nomenclatura Stitch → Tailwind

| Variável Stitch | Equivalente Tailwind |
|---|---|
| `--color-primary-500` | `colors.primary.500` |
| `--font-family-sans` | `fontFamily.sans` |
| `--font-size-sm` | `fontSize.sm` |
| `--spacing-4` | `spacing.4` |
| `--radius-md` | `borderRadius.md` |
| `--shadow-card` | `boxShadow.card` |

---

## Padrões HTML gerados pelo Stitch

### Classes Tailwind inline
O Stitch normalmente gera HTML com classes Tailwind diretamente:

```html
<div class="flex items-center gap-4 p-6 bg-white rounded-lg shadow-card border border-neutral-200">
  <div class="w-10 h-10 rounded-full bg-primary-100 flex items-center justify-center">
    <span class="text-primary-600 font-semibold text-sm">NF</span>
  </div>
  <div>
    <h3 class="text-sm font-semibold text-neutral-900">Nome do Cliente</h3>
    <p class="text-xs text-neutral-500">cliente@email.com</p>
  </div>
</div>
```

### Inferência de componentes via classes

```python
# Mapeamento de padrões de classe → componente
CLASS_TO_COMPONENT = {
    r'rounded-full.*font-semibold.*text-[a-z]+-\d':   ("avatar",      "media"),
    r'shadow.*rounded.*border':                         ("card",        "data"),
    r'fixed.*bottom.*right.*z-\d+':                    ("toast",       "feedback"),
    r'fixed.*inset-0.*z-\d+':                          ("modal",       "overlays"),
    r'flex.*overflow-x-auto.*gap':                     ("tabs",        "navigation"),
    r'w-\d+.*shrink-0.*border-r':                      ("sidebar",     "layout"),
    r'rounded-full.*text-xs.*px-2':                    ("badge",       "feedback"),
    r'w-full.*border.*rounded.*px-3.*py-2.*text-sm':   ("input",       "forms"),
    r'animate-spin|animate-pulse':                     ("spinner",     "feedback"),
    r'overflow-hidden.*h-\d+.*bg.*rounded-full':       ("progress",    "feedback"),
}
```

---

## Como chamar o MCP Stitch corretamente

### Chamada para obter o código de uma tela

A instrução que o usuário cola já define o que buscar. Use-a diretamente:

```
Tool: stitch_get_ui_by_id  (ou equivalente do MCP Stitch disponível)
Input: {
  "project_id": "<project.id>",
  "screen_id":  "<screen.id>"
}
```

**Estratégia de chamada em lote:**
- Chamar todas as telas em sequência (não há dependência entre elas)
- Salvar cada resposta antes de prosseguir para a próxima
- Se uma tela falhar, continuar com as demais e registrar a falha

### Baixar preview com curl

Se o Stitch retornar uma URL de preview:
```bash
curl -L "https://storage.googleapis.com/..." -o /tmp/ds-work-xxx/screens/<slug>/preview.png
```

---

## Mapeamento de telas → categorias de componentes

Dado o projeto "Dashboard Administrativo" com telas como:

| Tela Stitch | Componentes esperados |
|---|---|
| Gestão de Clientes (CRM) | data-table, card, badge, input, button, pagination, modal, avatar |
| Prontuário Digital | card, tabs, accordion, form-group, input, select, textarea, file-upload |
| Gestão de Produtos | data-table, stat-card, badge, button, modal, image, input, select |
| Gestão de Pontos | stat-card, progress, badge, card, timeline |
| Agenda Global | calendar, card, modal, badge, button, avatar, tabs |
| Dashboard Admin | stat-card, chart-placeholder, card, badge, table, navbar, sidebar |

---

## Detecção de tema (dark/light mode)

Verificar se o Stitch gerou suporte a dark mode:

```css
/* Indícios de dark mode no CSS gerado */
@media (prefers-color-scheme: dark) { ... }
.dark .bg-white { ... }
[data-theme="dark"] { ... }
```

Se detectado: documentar no design system como feature disponível.
