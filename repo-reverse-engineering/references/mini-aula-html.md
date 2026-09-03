# Mini aula HTML — estrutura e diretrizes

Especificação de `repository-mini-class.html`, a entrega principal. Leia este arquivo por completo antes de gerar o HTML.

## Requisitos do arquivo

- Autocontido CSS e JS inline, sem dependência obrigatória de CDN, sem imagens externas (SVGs embutidos).
- Responsivo (desktop e mobile), imprimível sem perda de conteúdo, acessível e semanticamente estruturado (headings corretos, landmarks, contraste adequado).
- HTML5, CSS e JavaScript mínimo. Sem frameworks pesados.
- Fundo claro; dark mode não é obrigatório.
- Navegável navegação lateral ou superior com âncoras para as seções.

## Estrutura obrigatória (nesta ordem)

### 1. Capa
Nome do projeto; descrição em uma frase; URL do repositório; branch; commit analisado; data da análise; stack principal; status da execução.

### 2. O projeto em dois minutos
O que é; qual problema resolve; para quem serve; como funciona em alto nível; qual é o principal fluxo. Deve permitir compreender o projeto sem conhecer o código.

### 3. Mapa do sistema
Visão arquitetural reduzida com caixas, setas e relacionamentos em CSS ou SVG local. Exemplo de esqueleto

```text
Interface → Camada de aplicação → Domínio → Persistência e integrações
```

Nada de diagramas decorativos sem significado técnico.

### 4. Estrutura do repositório
Somente diretórios e arquivos essenciais, com a responsabilidade de cada um em uma frase

```text
app
  Actions       Casos de uso e operações de aplicação
  Models        Modelos persistidos
routes
  api.php        Endpoints da API
```

### 5. Fluxos principais
Os fluxos selecionados na Fase 5, em sequência visual. Cada fluxo entrada, processamento, persistência, efeitos colaterais, saída e arquivos envolvidos.

### 6. Conceitos essenciais
Principais conceitos do domínio ou da arquitetura, em linguagem técnica mas didática. Não transformar em glossário excessivo.

### 7. Como executar
Separado em Pré-requisitos, Instalação, Configuração, Execução, Testes, Build, Diagnóstico. Comandos validados na execução controlada ou claramente marcados como inferidos. Variáveis de ambiente extraídas de arquivos reais (`.env.example`, configs, docs) — nunca inventadas.

### 8. Onde modificar
Onde um desenvolvedor atua para adicionar funcionalidade; modificar uma regra; criar rotaendpoint; alterar persistência; adicionar testes; integrar serviço externo; alterar a interface. Adaptado à arquitetura real encontrada.

### 9. Qualidade e riscos
Pontos fortes, riscos, débitos técnicos, lacunas de teste e pontos de atenção operacionalmanutenção. Linguagem direta.

### 10. Próximos passos
Recomendações priorizadas (P0–P3), limitadas às de maior valor.

### 11. Referências internas
Os principais arquivos usados como evidência (10 a 30). Não incluir centenas.

## Diretrizes visuais

A interface deve transmitir qualidade de documentação técnica premium fundo claro, contraste elevado, tipografia limpa, largura confortável de leitura, cards discretos, divisores, badges, blocos de código, chamadas de atenção, hierarquia visual forte, espaçamento consistente. Tabelas somente quando realmente necessárias.

Sem excesso de gradientes, sombras, animações ou efeitos. A aparência prioriza leitura e compreensão.

Paleta sugerida

```css
--background #f7f7f5;
--surface #ffffff;
--text #171717;
--muted #666666;
--border #deded8;
--primary #b7791f;
--primary-soft #fff7df;
--success #217a4a;
--warning #a46100;
--danger #b42318;
```

## Controle de extensão

Metas aproximadas

```text
Tempo de leitura 8 a 15 minutos
Seções 8 a 12
Fluxos detalhados 2 a 5
Arquivos citados 10 a 30
Pontos fortes 3 a 7  Riscos 3 a 7  Recomendações 3 a 7
```

Regras de concisão elimine repetições; não explique conceitos básicos da linguagem; não copie o README; não liste arquivos sem explicar relevância; não documente cada classe; não trate configurações triviais como descobertas; aprofunde apenas componentes centrais; prefira precisão a volume.

## Validação

Antes de entregar, abrarenderize o HTML localmente e confirme navegação funcional, seções completas, nenhum recurso externo obrigatório, legível em largura estreita e sem segredos expostos.