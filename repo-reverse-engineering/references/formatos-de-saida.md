# Formatos de saída

Formatos dos artefatos secundários. O HTML principal está especificado em `mini-aula-html.md`.

## repository-inventory.json

Estrutura legível por máquina com o inventário consolidado:

```json
{
  "repository": {
    "url": "",
    "branch": "",
    "commit": "",
    "analyzed_at": ""
  },
  "stack": [
    { "name": "", "role": "", "confidence": "alta|media|baixa", "evidence": [] }
  ],
  "architecture": {
    "type": "",
    "confidence": "",
    "evidence": []
  },
  "entrypoints": [],
  "modules": [],
  "domain_concepts": [
    { "name": "", "status": "confirmada|inferencia|hipotese", "evidence": [] }
  ],
  "main_flows": [],
  "data_sources": [],
  "external_integrations": [],
  "commands": {
    "install": [],
    "run": [],
    "test": [],
    "build": []
  },
  "strengths": [],
  "risks": [],
  "recommendations": [
    { "priority": "P0|P1|P2|P3", "problem": "", "action": "", "evidence": [] }
  ]
}
```

Campos sem dados ficam como listas vazias — não invente conteúdo para preencher o schema.

## execution-report.md

Registro fiel do que foi (e não foi) executado:

- ambiente (ferramentas e versões disponíveis);
- modo de execução aplicado;
- comandos planejados;
- comandos executados — para cada um: comando, status, duração, resultado resumido e erro relevante;
- falhas encontradas (sem omissões);
- limitações (rede, ferramentas ausentes, tempo, etapas rebaixadas para análise estática);
- partes do sistema não avaliadas;
- nível de confiança geral da análise.

## analysis-summary.md

Resumo técnico em Markdown que serve de base para o HTML: stack com evidências, arquitetura identificada, conceitos de domínio (com classificação confirmada/inferência/hipótese), fluxos rastreados, avaliação de saúde por categoria, pontos fortes, riscos e recomendações priorizadas.

É o registro bruto e rastreável; o HTML é a versão didática. Divergências entre os dois são proibidas.

## diagrams/

`architecture.svg` e `main-flow.svg`: SVGs locais, simples, legíveis, refletindo exatamente o que foi confirmado na análise. Sem fontes ou imagens externas.