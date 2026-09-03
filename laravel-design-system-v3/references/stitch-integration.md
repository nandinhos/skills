# Integração com MCP Stitch (Google)

O Google Stitch é uma ferramenta de design system que expõe uma API via MCP.
Esta referência documenta como usar o MCP Stitch dentro do fluxo da skill.

---

## Verificação de disponibilidade

Antes de usar, confirme que o servidor MCP Stitch está ativo na sessão:

```python
# A skill verifica automaticamente na ingestão
# Se não disponível, cai para Fonte A (código-fonte)
available_mcps = get_available_mcp_servers()
stitch_available = "stitch" in available_mcps or "google-stitch" in available_mcps
```

---

## Operações disponíveis no MCP Stitch

### 1. Listar design files
```
mcp_call: stitch.list_files
params: {}
returns: [{ id, name, last_modified, thumbnail_url }]
```

### 2. Exportar tokens de design
```
mcp_call: stitch.export_tokens
params: { file_id: "string" }
returns: {
  colors: { name: hex_value },
  typography: { style_name: { font, size, weight, line_height } },
  spacing: { name: value },
  effects: { shadow_name: css_value }
}
```

### 3. Listar componentes
```
mcp_call: stitch.list_components
params: { file_id: "string", include_variants: true }
returns: [{
  id, name, category,
  variants: [{ name, props: {} }],
  states: ["default", "hover", "active", "disabled", "error"]
}]
```

### 4. Exportar assets
```
mcp_call: stitch.export_assets
params: { file_id: "string", format: "svg|png", scale: 1|2|3 }
returns: [{ name, url, format }]
```

### 5. Obter tokens de um componente específico
```
mcp_call: stitch.get_component_tokens
params: { file_id: "string", component_id: "string" }
returns: { colors: {}, spacing: {}, typography: {} }
```

---

## Mapeamento Stitch → Tailwind

### Cores
```python
# Stitch retorna: { "Brand/Primary/500": "#0ea5e9" }
# Mapear para Tailwind: { "primary": { "500": "#0ea5e9" } }

def map_stitch_colors_to_tailwind(stitch_colors):
    tailwind_colors = {}
    for key, value in stitch_colors.items():
        parts = key.split("/")
        # "Brand/Primary/500" → palette="primary", shade="500"
        if len(parts) == 3:
            _, palette, shade = parts
            palette = palette.lower()
            if palette not in tailwind_colors:
                tailwind_colors[palette] = {}
            tailwind_colors[palette][shade] = value
    return tailwind_colors
```

### Tipografia
```python
# Stitch retorna: { "Heading/H1": { font: "Inter", size: 36, weight: 700 } }
# Mapear para escala Tailwind e fontFamily

def map_stitch_typography(stitch_type):
    result = { "fontFamily": {}, "fontSize": {} }
    for name, style in stitch_type.items():
        font_key = style["font"].lower().replace(" ", "-")
        result["fontFamily"][font_key] = [style["font"], "sans-serif"]
        size_key = name.split("/")[-1].lower()  # "H1" → "h1"
        result["fontSize"][size_key] = [f"{style['size']}px", {
            "lineHeight": f"{style.get('line_height', style['size'] * 1.2)}px",
            "fontWeight": str(style["weight"])
        }]
    return result
```

### Sombras
```python
# Stitch retorna CSS shadow diretamente
# { "Shadow/Card": "0 4px 6px -1px rgba(0,0,0,0.1)" }

def map_stitch_shadows(stitch_effects):
    return {
        name.split("/")[-1].lower(): value
        for name, value in stitch_effects.items()
        if name.startswith("Shadow/")
    }
```

---

## Fluxo de sincronização Stitch → Código

```
1. Stitch atualiza tokens (designer)
         ↓
2. mcp_call: stitch.export_tokens(file_id)
         ↓
3. Comparar com design-system.json atual
         ↓
4. Gerar DIFF de tokens alterados
         ↓
5. Apresentar ao usuário:
   "3 cores alteradas, 1 fonte nova, 2 tamanhos ajustados"
         ↓
6. Confirmar → atualizar tailwind.config.js + design-tokens.css
         ↓
7. Atualizar versão no design-system.json (semver minor)
         ↓
8. Rodar: npm run build (via orquestração)
```

---

## Mapeamento de componentes Stitch → Blade

| Componente Stitch | Componente Blade gerado | Livewire necessário? |
|---|---|---|
| Button (Primary/Secondary/Ghost) | `<x-actions.button>` | Não |
| Input/Text | `<x-forms.input>` | Não |
| Input/Select | `<x-forms.select>` | Não |
| Card/Default | `<x-data.card>` | Não |
| Modal/Default | `<x-overlays.modal>` | Sim (estado) |
| Table/DataTable | `<x-data.data-table>` | Sim (paginação, sort) |
| Toast/Notification | `<x-feedback.toast>` | Sim (eventos) |
| Navigation/Sidebar | `<x-layout.sidebar>` | Sim (mobile toggle) |
| Navigation/Tabs | `<x-navigation.tabs>` | Sim (estado ativo) |

---

## Configuração do servidor MCP Stitch

No `claude_desktop_config.json` ou equivalente:
```json
{
  "mcpServers": {
    "stitch": {
      "command": "npx",
      "args": ["-y", "@google/stitch-mcp"],
      "env": {
        "GOOGLE_API_KEY": "sua-chave-aqui"
      }
    }
  }
}
```

---

## Limitações conhecidas

- O Stitch não exporta lógica de interação Alpine.js — deve ser definida manualmente
- Componentes com muitos estados podem gerar variantes excessivas — filtrar pelo uso real
- Assets em PNG do Stitch precisam ser convertidos para SVG quando possível
- Tokens de animação/transição não são exportados pelo Stitch — usar defaults Tailwind
