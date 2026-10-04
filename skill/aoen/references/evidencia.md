# O que foi medido

O método foi submetido a um experimento controlado antes de virar skill. Os
dados brutos, prompts e scripts estão em
<https://github.com/raphamoral/aoen-experiment>.

## Desenho

Cem ideias de produto foram cruzadas com sete abordagens arquiteturais — AOEN,
Clean Architecture, Hexagonal, Twelve-Factor, Evolutionary Architecture,
Architecture for Flow e uma condição sem framework. Cada combinação gerou uma
proposta de arquitetura, avaliada por um avaliador automatizado em nove
critérios de zero a dez. São 700 propostas e 6.300 pontos de dados.

## Resultado principal

| abordagem | média |
|---|---|
| AOEN | 8,91 |
| Architecture for Flow | 8,19 |
| Evolutionary Architecture | 8,05 |
| Twelve-Factor App | 7,84 |
| sem framework | 7,69 |
| Hexagonal Architecture | 7,61 |
| Clean Architecture | 7,20 |

Na comparação pareada — mesma ideia, proposta contra proposta — o AOEN superou
cada rival em pelo menos 97 dos 100 casos.

## O que o experimento derrubou

O prompt do AOEN exigia uma resposta com dezessete campos, dez deles
correspondendo a critérios da avaliação. Os concorrentes exigiam de dez a treze
campos, com três a quatro correspondências. Isso é uma variável de confusão: não
dá para saber se a vantagem vem do método ou do formulário.

Um segundo experimento nivelou todos os braços em dezessete campos, cada um no
vocabulário canônico da própria fonte, e acrescentou dois controles sem
framework nenhum:

| braço | campos | média |
|---|---|---|
| AOEN | 17 | 8,92 |
| **sem framework, formulário rico** | **17** | **8,80** |
| Architecture for Flow nivelado | 17 | 8,09 |
| Clean Architecture nivelado | 17 | 7,14 |
| sem framework, formulário simples | 10 | 6,86 |

**O formulário vale 1,95 ponto. O método, além do formulário, vale 0,11.**

Nivelar os concorrentes não os ajudou: as variações ficaram entre mais 0,07 e
menos 0,36. Interrogar o Clean Architecture a fundo sobre entidades, casos de
uso e regra de dependência não produz decisões orientadas a negócio, porque não
é disso que ele trata.

## O que isso significa para esta skill

A conclusão honesta é que **as perguntas e a estrutura da resposta são o
método**. Não a nomenclatura, não o sequenciamento em fases, não a fundamentação
teórica. Um prompt que faça as mesmas perguntas sem nunca mencionar "AOEN" chega
praticamente ao mesmo lugar.

É por isso que esta skill prescreve um formato de saída e insiste nele: é a
parte que a medição sustenta. E é por isso que ela não pede para você acreditar
em nada — as quatro perguntas ou produzem decisões melhores no seu caso, ou não.

Ressalva que corta nos dois sentidos: o formulário do controle neutro foi
construído a partir das mesmas dimensões que o método prescreve, sem a
nomenclatura. O teste comparou o método com uma versão anônima de si mesmo, e o
empate pode ser lido como evidência de que as dimensões *são* a contribuição.
