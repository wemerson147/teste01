# Checklist de verificação para `revisor` e `qa`

> Aproveita a boa ideia do Superpowers ("evidência antes de afirmação") dentro da governança do Jarvis, sem instalar nada. Rascunho para incorporar aos agentes `revisor` e `qa` pelo fluxo normal (a sessão coordenadora altera `.claude/agents/`, depois sincroniza).

## Regra central

Nenhuma tarefa é declarada concluída sem **evidência rastreável**. "Deve funcionar" não é evidência.

## Bloco que o agente preenche antes de declarar concluído

| Item | Resposta |
|---|---|
| O que foi pedido (critério de aceite da tarefa) | |
| O que foi entregue (arquivos reais tocados) | |
| Comando ou conferência que comprova cada critério | |
| Resultado observado (sucesso, falha, não executado) | |
| O que **não** foi verificado e por quê | |
| Conteúdo confidencial tocado? (caminho da nota, nunca o conteúdo) | |

## Regras

1. **Critério sem evidência vira pendência**, nunca "concluído".
2. **Não executado** é um resultado válido e deve ser escrito como tal. Nunca presumir que passou.
3. Falha encontrada não é escondida nem contornada: vira achado no relatório de QA.
4. Teste que falhou não é pulado, desativado ou "ajustado" para passar.
5. Se a verificação exigiria ler nota confidencial, a tarefa para e vira pendência para o usuário decidir (portão `external_delivery`).
6. O relatório cita o caminho dos arquivos. Não copia conteúdo de nota para dentro do repositório.

## Frases proibidas no relatório (sinal de afirmação sem prova)

"deve estar funcionando", "provavelmente passa", "parece ok", "tudo certo" sem comando ou conferência ao lado.

## Como aplicar no Jarvis real

1. Coordenador copia o bloco para o corpo dos agentes `revisor` e `qa` em `.claude/agents/`.
2. Roda `sincronizar-agentes.ps1` e depois `validar-orquestrador.ps1`.
3. Mede por 2 semanas: quantos handoffs o gate recusa por falta de evidência.
