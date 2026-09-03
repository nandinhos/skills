# Seleção Inteligente de Modelos

## Matriz de Seleção

| Contexto | Modelo | Justificativa |
|----------|--------|---------------|
| Arquitetura | `analytical` | Análise profunda, múltiplas abordagens |
| Decisões técnicas | `analytical` | Trade-offs complexos |
| Implementation | `balanced` | Equilíbrio velocidade/qualidade |
| Refatoração simples | `fast` | Mudanças precisas, rápidas |
| Refatoração complexa | `balanced` | Maior análise necessária |
| Bug análise | `reasoning` | Raciocínio lógico, causa raiz |
| Performance debugging | `reasoning` | Padrões de bottleneck |
| Validação de código | `deep` | Verificação minuciosa |
| Code review | `deep` | Análise detalhada |
| Documentação | `balanced` | Clareza + precisão |
| Prototyping | `fast` | Velocidade > perfeição |
| Testes | `balanced` | Coverage + qualidade |

## Selecção por Complexidade

```
LOW complexity
└── fast: 够快,来得快

MEDIUM complexity
└── balanced: 既快又准

HIGH complexity
└── analytical ou deep: 需要深入分析

VERY HIGH complexity
└── 先 analytical, 再 balanced
```

## Selecção por Tipo de Output

| Output | Modelo Recomendado |
|--------|-------------------|
| Código production | `balanced` 或 `deep` |
| Código protótipo | `fast` |
| Análise | `analytical` |
| Documentação | `balanced` |
| Debugging | `reasoning` |
| Tests | `balanced` |
| Architecture | `analytical` |
| Review | `deep` |

## Selecção por Stack

| Stack | Modelo | Notas |
|-------|--------|-------|
| Laravel/PHP | `balanced` | PHP tooling maduro |
| Node.js | `balanced` | JavaScript ecosystem |
| Python/ML | `analytical` | Data/科学需要分析 |
| Go | `fast` | Simplicity, velocidade |
| Rust | `balanced` | Safety + performance |
| React/Vue | `balanced` | Component-based |
| Mobile | `balanced` | Cross-platform |

## Exemplos de Uso

```bash
# Arquitetura - análise profunda
agy --model=analytical "Design architecture for payment system"

# Bug - raciocínio lógico
agy --model=reasoning "Debug: race condition in concurrent requests"

# Validação - verificação minuciosa
agy --model=deep "Review security of authentication implementation"

# Refatoração - rápido e preciso
agy --model=fast "Extract method to reduce duplication in UserService"

# Produção - equilíbrio
agy --model=balanced "Implement JWT refresh token flow"
```

## Fallback Strategy

Se modelo selecionado não disponível:

```
1. Tentar modelo preferido
2. Se unavailable → tentar balanced
3. Se unavailable → tentar fast
4. Se todos unavailable → abortar com erro
```

## Model Info

| Modelo | Velocidade | Profundidade | Custo |
|--------|------------|--------------|-------|
| analytical | Slow | Very High | High |
| deep | Slow | High | Medium-High |
| balanced | Medium | Medium | Medium |
| fast | Fast | Low-Medium | Low |
| reasoning | Medium | High | Medium |
