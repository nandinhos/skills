# Modelo Canônico — Systematic Debugging

Este é o diagrama de referência que define o padrão visual desta skill. Toda saída de Skill Flow deve ser comparável a este modelo.

---

## METADADOS

```yaml
título: "FLUXO: SKILL DE DEBUG SISTEMÁTICO"
tagline: "Orquestração inteligente para isolar, resolver e aprender com problemas de forma contínua"
tipo: skill-flow
nós principais: 13
container central: "SYSTEMATIC DEBUGGING" (5 sub-passos)
aside: "SOBRE A SKILL" (4 bullets)
faixa de resumo: 8 ícones
loop de evolução: sim (do nó 13 ao nó 1)
```

---

## INVENTÁRIO DE NÓS

### Header
- **Título** `28–32px` peso 800
- **Tagline** `14–16px` peso 400 cor cinza

### Fluxo principal — topo (linear horizontal)
| # | Cor | Ícone | Título | Microcopy |
|---|---|---|---|---|
| 1 | Azul | 📋 clipboard-list | INÍCIO | "Orquestrador define uma tarefa para o Agente (LLM)." |
| 2 | Verde | 🤖 bot | EXECUÇÃO DA TAREFA | "O Agente executa a tarefa seguindo o plano definido pelo orquestrador." |
| 3 | Laranja | ⚠️ alert-triangle | DETECÇÃO DE PROBLEMA | "Se algo der errado (pane/erro), o Agente PARA e aciona o modo SYSTEMATIC DEBUGGING." |

### Container roxo central — "SYSTEMATIC DEBUGGING"
| # | Ícone | Título | Microcopy |
|---|---|---|---|
| 4.1 | 🔍 search | ISOLAR A PANE | "Tentar reproduzir e isolar o problema ao mínimo possível." |
| 4.2 | 🎯 target | ENCONTRAR A CAUSA RAIZ | "Analisar profundamente para identificar a causa raiz do problema." |
| 4.3 | 📄 file-text | CHECAR CONTEXT7 | "Buscar informações e exemplos relevantes no Context7." |
| 4.4 | 📚 book-open | CONSULTAR DOCUMENTAÇÃO OFICIAL | "Consultar documentação oficial da tecnologia/ferramenta envolvida." |
| 4.5 | ✅ check-circle | VALIDAR E TESTAR A SOLUÇÃO | "Aplicar a solução encontrada e validar se o problema foi resolvido." |

### Aside — "SOBRE A SKILL" (à direita do container)
- ⚡ Superpoderes (Habilidades) que o Agente vai adquirindo e aprimorando
- 🕓 Possui CHANGELOG para rastrear todas as mudanças
- 🗂️ Tem VERSIONAMENTO para garantir evolução controlada
- 📚 Baseada em LIÇÕES APRENDIDAS reais e validadas

### Decisão 1 — diamante
| # | Pergunta | SIM | NÃO |
|---|---|---|---|
| 6 | "PROBLEMA RESOLVIDO?" | → Nó 7 | ↑ volta ao Container 4 |

### Pós-decisão (registro e aprendizado)
| # | Cor | Ícone | Título | Microcopy |
|---|---|---|---|---|
| 7 | Amarelo | 📋 clipboard | REGISTRAR LIÇÃO APRENDIDA | "Documentar: Problema · Causa raiz · Solução aplicada · Referências (docs, links, exemplos) · Validação realizada" |
| 8 | Azul | ⚖️ scale | COMPARAR COM LIÇÕES EXISTENTES | "Confrontar com a base de lições aprendidas já existentes." |

### Decisão 2 — diamante
| # | Pergunta | SIM | NÃO |
|---|---|---|---|
| 9 | "É UMA LIÇÃO NOVA E VALIDADA?" | → Nó 10 | → Nó (lição já existe) |

### Branches finais
| # | Cor | Ícone | Título | Microcopy |
|---|---|---|---|---|
| 10 | Laranja | ✨ sparkles | ATUALIZAR / CRIAR SKILL | "Adicionar a nova lição à skill ou atualizar a existente com as novas informações." |
| 11 | Vermelho/Coral | 💪 dumbbell | SKILL MAIS FORTE | "A skill é aprimorada e o Agente recebe um novo 'superpoder' (habilidade)!" |
| — | Cinza | 📁 folder | LIÇÃO JÁ EXISTE | "Não é necessário criar ou atualizar a skill." |
| 12 | Ciano | 📝 history | VERSIONAMENTO E CHANGELOG | "Registrar no CHANGELOG o que mudou · Incrementar versão da skill · Manter histórico de evolução" |
| 13 | Verde | 🔄 refresh-cw | EVOLUÇÃO CONTÍNUA | "O ciclo se repete: a cada problema resolvido, a skill fica mais inteligente e completa." |

### Loop de retorno
- Do nó 13 ao nó 1 com seta curva (Bezier)
- Label da seta (vertical, à esquerda): "NOVAS TAREFAS, NOVOS DESAFIOS, MAIS APRENDIZADO."

### Faixa "EM RESUMO" (rodapé)
```
⚠️             🔍              ✅          📋               ⚖️         ✨              💪           🔄
Problema   →   Debug       →   Resolveu →  Registra     →   Compara →  Atualiza/   →  Skill    →   Ciclo
aconteceu      Sistemático                  lição                       Cria             mais         contínuo
                                            aprendida                   Skill            forte
```

---

## DIMENSÕES DO DIAGRAMA

```
canvas:        1024 x 1280 px (proporção 4:5, encaixa em A4 vertical)
margem:        40px todos os lados
header:        80px de altura
faixa resumo:  100px de altura
área útil:     944 x 1060 px
```

---

## REGRAS APLICADAS (verificação de conformidade)

| Princípio | Como aparece neste diagrama | ✓ |
|---|---|---|
| 3.1 Cor por semântica | 7 cores, todas mapeadas a papéis | ✅ |
| 3.2 Card-based | Todo nó tem nº + título + ícone + descrição | ✅ |
| 3.3 Ícone funcional | Cada ícone reforça o verbo do título | ✅ |
| 3.4 Progressão Z | Top horizontal → meio vertical → branches laterais | ✅ |
| 3.5 Containers | Container roxo + aside tracejado + faixa resumo | ✅ |
| 3.6 Microcopy | Toda descrição ≤20 palavras, verbo de ação no início | ✅ |

---

## OBSERVAÇÕES PARA REPLICAR

1. **A linearidade horizontal do topo (1→2→3) cria respiro** antes do mergulho no subprocesso. Não pule isso — diagramas que começam direto no container vertical ficam claustrofóbicos.

2. **O container roxo é generoso em padding** (24–32px). Não economize espaço aqui — esse é o "coração" do diagrama.

3. **O aside tracejado funciona como rodapé visual** do container. Ele ancora a leitura à direita enquanto o fluxo continua descendo à esquerda.

4. **Os 2 diamantes de decisão estão visualmente isolados** — não dentro de containers. Isso reforça que decisão é um momento especial, separado do "fazer".

5. **A faixa "EM RESUMO" é o TL;DR** — sempre presente em diagramas de skill, sempre com 6–9 ícones, sempre com tracejado azul. É a assinatura visual do padrão.

6. **A seta de retorno (loop) é curva**, não em ângulos retos. Curvas comunicam ciclo orgânico; ângulos retos comunicam interrupção.

---

## TYPO DETECTADO NO ORIGINAL

O diagrama de referência tem "SYSTEMATIC THE BUGING" — o correto é "SYSTEMATIC DEBUGGING". Em todas as gerações futuras desta skill, padronizar como **SYSTEMATIC DEBUGGING**.
