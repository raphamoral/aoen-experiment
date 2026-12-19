# Teste do AOEN em um novo cenário: protocolo

Escrito em 15/12/2026, antes de gerar as ideias e antes de qualquer resultado.

## Pergunta
O resultado do AOEN se mantém em produtos que não são SaaS e com um avaliador diferente?

## Ideias
- 30 ideias de software fora do modelo SaaS, 5 de cada um de 6 tipos.
- Geradas por `gerar_ideias.py`, em uma única chamada ao `claude` (WSL). O pedido não cita o AOEN nem os critérios.
- Todas as 30 são usadas. Não há escolha nem sorteio depois da geração.
- A geração só é refeita se a conferência automática falhar (quantidade, repetição, menção a SaaS). Toda tentativa fica guardada.
- Estas ideias são novas. O script não é o que gerou as 100 ideias do TCC, que não foi preservado.

## Abordagens (mesmos prompts do TCC)
| Nome | Origem | Campos |
|---|---|---|
| aoen | rodada principal | 17 |
| arch_flow_rico | teste de simetria (melhor concorrente nivelado) | 17 |
| linha_base_rica | teste de simetria, sem framework | 17 |
| linha_base_simples | teste de simetria, sem framework | 10 |

Única mudança, igual nas quatro: "produto SaaS" vira "produto de software".

## Modelos
- Gerador: claude-sonnet-5, o mesmo do TCC.
- Avaliador: claude-opus-5-5, diferente do gerador, mas do mesmo fabricante.
- Todas as chamadas sem memória do usuário, sem ferramentas e em pasta vazia.

## Avaliação cega
- O avaliador não recebe o nome da abordagem.
- Os nomes dos campos viram "item_01", "item_02"..., nas quatro abordagens.
- O nome dos frameworks, de autores e a palavra "fase N" são retirados do texto.
- O vocabulário próprio de cada abordagem continua no texto, então a cegueira não é total.
- Os nove critérios e a escala são os do TCC.

## Análise
- Nota de cada proposta: média simples dos nove critérios.
- Comparação principal: AOEN menos linha_base_rica, pareada por ideia, com IC de 95% (t, 29 graus de liberdade).
- Se o intervalo incluir zero, conclui-se que não houve diferença detectável.
- Comparações secundárias: AOEN contra as outras duas, cada critério e cada tipo de produto. São descritivas.
- O resultado é relatado seja qual for.

## Total
120 gerações + 120 avaliações = 240 chamadas, mais 1 para as ideias. Repetições por falha ficam registradas em `resultados/tentativas.jsonl`.

## Adendo: segunda avaliação, com justificativa

Escrito em 19/12/2026, depois de ver o resultado da primeira avaliação e antes de rodar a segunda.

- Motivo: na primeira avaliação o AOEN teve nota menor em custo e em coerência, e o avaliador devolvia só as notas, sem dizer por quê.
- O que se repete: apenas a avaliação. As 30 ideias e as 120 propostas são as mesmas, sem nova geração.
- O que muda: para cada critério, o avaliador escreve primeiro uma frase de justificativa e depois a nota. Critérios, escala, modelo avaliador e texto sem identificação continuam iguais.
- Pedir justificativa pode mudar as notas. Por isso as duas avaliações são relatadas, lado a lado, e a primeira não é apagada (pasta `resultados`). A segunda fica em `resultados_justificado`.
- A análise é a mesma do protocolo. Comparação principal: AOEN menos linha_base_rica.
- As justificativas são lidas para explicar as diferenças por critério. Essa leitura é descritiva.
- Total: mais 120 chamadas.
