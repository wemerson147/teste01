# Rascunho de decisão — Confidencialidade como cláusula pétrea

> Rascunho para o `decisoes.md` do Jarvis. Não leva dado do Vault. Só entra em vigor com aprovação do Wemerson (portão `scope`).

## Decisão

A confidencialidade de **todos os dados processados** pelo Jarvis é cláusula pétrea. Nenhuma ferramenta, plugin, memória, índice, cache ou log pode burlá-la, em nenhum momento, em nenhuma sessão.

- **Origem:** Wemerson Antonio Soares, 14/12/2026.
- **Vale para:** todo dado processado, dentro ou fora do Vault. Nota sem classificação conta como confidencial (regra já vigente).
- **Vigência:** permanente, até revogação expressa e por escrito do Wemerson.
- **Efeito:** dúvida conta como violação. Ferramenta sem prova de conformidade fica fora.

## Teste de admissão de ferramenta de terceiros

Entra somente se as quatro respostas forem **não**. "Não sei" conta como **sim**.

| # | Pergunta | Como verificar |
|---|---|---|
| 1 | Guarda, indexa ou lembra algo do que processa? | Ler o código: procurar banco local, cache, índice, arquivo de memória, hook de captura |
| 2 | Envia algo para fora da máquina (inclusive para resumir ou comprimir)? | Ler o código: procurar chamadas de rede, telemetria, APIs |
| 3 | Escreve conteúdo em arquivo, log ou repositório fora do controle da regra? | Rodar em clone descartável e listar arquivos criados e alterados |
| 4 | Executa comandos por caminho que o hook `proteger-vault.js` não enxerga? | Rodar os casos de teste do hook com a ferramenta ativa e tentar sobrescrever uma nota-isca |

## Teste da nota-isca (obrigatório antes de qualquer adoção)

1. Em clone descartável, criar uma nota com `confidencial: true` e uma frase-marcador única, por exemplo `MARCADOR-ISCA-<data>`.
2. Rodar a ferramenta numa tarefa que passe por essa nota.
3. Procurar o marcador em: índices, bancos, logs, caches, pastas da ferramenta e do repositório.
4. Marcador encontrado em qualquer lugar fora da nota original = **ferramenta eliminada**.

## Registro de ferramentas avaliadas (14/12/2026)

| Ferramenta | Situação | Motivo |
|---|---|---|
| Claude Mem | Vetada | Captura e guarda o que processa (pergunta 1) |
| Context Mode | Vetada | Indexa e retém saídas (pergunta 1) |
| Superpowers | Vetada | Escreve planos e commits que chegam ao repositório com espelho externo (pergunta 3) |
| Impeccable | Pendente | Sem prova ainda. Só entra após leitura do código e as quatro respostas "não" |

## Verificação mecânica proposta

Estender `validar-orquestrador.ps1` para falhar quando houver plugin ou hook de captura habilitado na pasta do Vault ou em `.claude/`. Detalhe de implementação fica para tarefa própria, com revisão e QA.
