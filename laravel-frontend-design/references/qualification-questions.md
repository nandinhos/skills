# Qualificação de Destino — Roteiro Completo

Estas perguntas são apresentadas APÓS o usuário escolher o destino (A/B/C).
Apresentar todas de uma vez — não fazer uma por uma.

---

## Destino A — TALL Stack

```
Perguntas sobre o projeto TALL Stack:

1. Projeto existente ou novo?
   [Existente] → qual o caminho?  [Novo] → Laravel 12 limpo

2. UI kit base além do Tailwind?
   [ ] Nenhum (Tailwind puro)  [ ] Flowbite  [ ] DaisyUI  [ ] Outro: ___

3. Dark mode?
   [S] Sim  [N] Não  [T] Talvez depois

4. Tipo principal de páginas:
   [ ] Landing pages / conversão
   [ ] Site institucional / portfólio
   [ ] Web app / SaaS interface
   [ ] Blog / conteúdo
   [ ] E-commerce frontend

5. Ícones preferidos:
   [ ] Heroicons (padrão)  [ ] Lucide  [ ] Outro: ___
```

## Destino B — Filament v5

```
Perguntas sobre o painel Filament v5:

1. Filament já instalado?
   [S] Sim → qual versão? (`composer show filament/filament`)
   [N] Não — instalação limpa

2. Pacotes Filament em uso:
   [ ] filament/filament (Panel Builder completo)
   [ ] filament/tables    [ ] filament/forms / filament/schemas
   [ ] filament/actions   [ ] filament/notifications
   [ ] filament/widgets   [ ] filament/infolists

3. ID do painel:
   ___  (padrão: admin)

4. Dark mode no painel:
   [Light] Forçar claro  [Dark] Forçar escuro  [System] Seguir OS

5. Funcionalidades esperadas no painel:
   [ ] CRUD Resources
   [ ] Dashboard com Widgets/Charts
   [ ] Multi-tenancy
   [ ] Custom Pages
   [ ] Notificações
```

## Destino C — Híbrido

```
Modo híbrido — tokens compartilhados entre páginas e painel.

1. Projeto existente?
   [S] Sim → caminho  [N] Novo

2. Filament já instalado?
   [S] Sim → versão e pacotes  [N] Não

3. ID do painel Filament:
   ___

4. Dark mode em:
   [ ] Páginas públicas  [ ] Painel  [ ] Ambos  [ ] Nenhum

5. Tipo de páginas públicas:
   [ ] Landing pages  [ ] Site  [ ] Web app  [ ] Blog  [ ] E-commerce

6. Prioridade:
   [ ] Páginas públicas primeiro  [ ] Painel primeiro  [ ] Ambos juntos
```

## Confirmação Universal

Após coletar respostas, sempre confirmar:

```
📋 Configuração:
  Kit:       [TALL Stack / Filament v5 / Híbrido]
  Projeto:   [existente em <caminho> / novo]
  Filament:  [não / v5 — pacotes: ...]
  Painel:    [id: <id>]
  Dark mode: [sim / não / system / ambos]
  Tipo:      [landing / site / webapp / ...]

Posso gerar o kit? [S] Sim  [N] Ajustar
```
