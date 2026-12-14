# Modelo de handoff de sessão

> Resolve o "que projeto é esse?" (o que o Claude Mem prometia) **sem guardar conteúdo**: é um resumo escrito conscientemente, por você ou pelo coordenador, que referencia notas por caminho e nunca as copia. Ao final de uma sessão, preencha e salve em `Orquestrador/projects/<PRJ-id>/handoff-sessao.md`. Na sessão seguinte, o agente lê só este arquivo para retomar.

## Regras

- **Nunca copiar conteúdo de nota confidencial.** Referenciar por caminho e escrever "confidencial".
- Nenhum nome de aluno, família, servidor ou paciente. Usar códigos (P01, A07).
- Tudo que não tem fonte é **hipótese** ou **pendência**. Nada de "acho que".
- Este arquivo é política de continuidade, não memória automática. Quem escreve é humano ou o coordenador, com revisão.

## Modelo

```markdown
# Handoff de sessão — PRJ-xxxx — AAAA-MM-DD

## Onde paramos
- Etapa do protocolo: <n>
- Última entrega concluída: <caminho do arquivo>

## Decisões desta sessão (também em decisoes.md)
- D-xx: <decisão> | quem decidiu | vale até

## O que está em andamento
- <tarefa> — responsável — estado (ativo/bloqueado/aguardando) — evidência: <caminho>

## Pendências
- <pendência> — responsável humano — prazo

## Notas confidenciais tocadas (apenas caminho)
- <caminho da nota> — confidencial

## Próximo passo objetivo
- <uma ação, com responsável>

## Fontes
- <arquivos reais consultados>
```

## Por que é seguro

- Escrito de propósito, curto e sem conteúdo sensível.
- Auditável: está em git na zona operacional, revisado como qualquer outro arquivo.
- Não cria segunda verdade: aponta para `decisoes.md`, `tarefas.md` e handoffs que já existem.
