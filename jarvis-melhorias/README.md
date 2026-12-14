# Melhorias para o Jarvis — versão compatível com a cláusula pétrea

Levantamento de 14/12/2026 sobre Superpowers, Claude Mem, Context Mode e Impeccable. Nenhum foi instalado. Do que cada um tem de positivo, foi construída uma versão **interna**, que não captura, não guarda e não envia dado.

**Regra-mãe:** a confidencialidade de todos os dados processados é cláusula pétrea. Nada aqui contém dado do Vault.

| # | Arquivo | Aproveita de | Onde entra no Jarvis | Estado |
|---|---|---|---|---|
| 1 | `01-decisao-confidencialidade.md` | (regra própria) | `decisoes.md`, com aprovação (portão `scope`) | Rascunho |
| 2 | `02-checklist-verificacao-revisor-qa.md` | Superpowers | Agentes `revisor` e `qa`, via coordenador | Rascunho |
| 3 | `03-handoff-de-sessao.md` | Claude Mem | `Orquestrador/projects/<PRJ-id>/handoff-sessao.md` | Rascunho |
| 4 | `04-resumir-saida.ps1` | Context Mode | `Orquestrador/scripts/` | **Testado** (PowerShell 7.4, Linux) |
| 5 | `05-skill-design-institucional/SKILL.md` | Impeccable | `.claude/skills/`, só com aprovação | Rascunho |

## Limites conhecidos do item 4

- A trava só reconhece saída que contenha `confidencial: true`. Se uma nota confidencial for impressa **sem** o frontmatter, a trava não a reconhece. Por isso o script não deve receber como bloco um comando que leia notas do Vault.
- Foi testado em PowerShell 7 no Linux. Falta rodar no Windows PowerShell 5.1 do Jarvis.
- Não passou por revisão e QA do fluxo do Orquestrador.

## Como aplicar (sequência sugerida)

1. Aprovar a decisão do item 1 (`scope`) e registrá-la em `decisoes.md`.
2. Testar o item 4 no Windows e mover para `Orquestrador/scripts/` pelo fluxo de worktree e gate.
3. Incorporar o item 2 aos agentes `revisor` e `qa` e medir por 2 semanas a taxa de recusa do gate por falta de evidência.
4. Adotar o item 3 em um projeto piloto.
5. Aprovar ou descartar o item 5 conforme haja entregável web.

## Pendente fora deste pacote

`impacto.ps1` e o mapa derivado (briefing de 06/09/2026). Dependem da estrutura real de `Orquestrador/`, que não está neste repositório.
