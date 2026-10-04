---
name: aoen
description: Deriva decisões de arquitetura a partir da estratégia de negócio, respondendo quatro perguntas em ordem — qual é o núcleo diferenciador, onde está o usuário, o que escala por configuração e quanto custa cada cliente. Use sempre que alguém for projetar a arquitetura de um produto de software que precisa se pagar, decidir a estrutura de um SaaS, escolher entre monolito e serviços, planejar multi-tenancy, estimar custo por cliente ou perguntar "como eu estruturo isso?" — inclusive quando a pergunta vier disfarçada de escolha de tecnologia ("Postgres ou Mongo?", "qual framework?"), porque nesses casos a decisão real costuma ser anterior à tecnologia. Use também ao revisar uma arquitetura existente quanto a viabilidade econômica, custo unitário ou capacidade de escalar clientes sem trabalho de engenharia.
---

# AOEN — arquitetura derivada da estratégia de negócio

Arquitetura de software costuma ser decidida por mérito técnico: desempenho,
manutenibilidade, aderência a padrões. Isso funciona quando alguém já garantiu
que o produto se paga. Quando não há essa garantia — produto novo, equipe
pequena, dinheiro contado — a arquitetura precisa responder antes a perguntas de
negócio, porque são elas que determinam se haverá um segundo ano.

Este método é uma sequência de quatro perguntas. Cada uma produz decisões
técnicas concretas, e cada uma só faz sentido depois da anterior.

## Antes de tudo: a forma vem antes da tecnologia

A falha mais comum não é escolher a tecnologia errada; é escolher tecnologia
cedo demais. Quem começa por "vou usar Django" ainda não sabe o que está
construindo, e a estrutura do framework passa a decidir a estrutura do produto.

Antes de nomear qualquer tecnologia, descreva o sistema como entrada,
transformação e saída. Qual dado entra, o que acontece com ele, o que sai e para
quem. Se você não consegue escrever isso em três frases, ainda não entendeu o
problema, e nenhuma escolha de banco vai resolver isso.

Só depois que a forma estiver clara é que as quatro perguntas abaixo têm
resposta útil.

## As quatro perguntas

### 1. O que construir e para quem? (valor)

Identifique o **núcleo**: o componente sem o qual o produto deixa de existir.
Não é o que dá mais trabalho, nem o que é mais interessante de programar — é o
que faz alguém pagar. Num marketplace de engenharia é o processamento 3D; num
diagnóstico automatizado é a análise; num editor colaborativo é a sincronização.

O núcleo precisa ser **substituível por dentro**: isolado atrás de uma
interface, de modo que trocar o motor não implique reescrever o produto. Ele é o
componente com maior probabilidade de mudar, porque é onde a tecnologia evolui
mais rápido e onde está o custo variável.

Decisões que saem daqui: o que é núcleo e o que é periferia; qual contrato
isola o núcleo; qual mercado é atendido.

### 2. Onde está o usuário? (alcance)

Cada interface é uma porta de entrada para um segmento, não uma conveniência
técnica. Um terminal atende quem automatiza; uma web atende quem precisa de
visibilidade; um aplicativo atende quem está em campo.

A pergunta não é quantas interfaces você consegue construir — é quais abrem
mercado que justifique o esforço. E a condição para que qualquer resposta seja
viável é a mesma: a lógica de negócio não pode morar na interface. Uma camada de
serviços que desconhece quem a chama é o que torna a segunda interface barata.

Decisões que saem daqui: quais interfaces existem e por quê; onde vive a lógica;
qual o contrato entre serviço e interface.

### 3. O que escala por configuração? (escala)

A pergunta reveladora não é "o que muda por cliente?", que leva a customização
e a uma base de código por cliente. É **"o que eu consigo tornar genérico o
bastante para servir muitos contextos?"**.

O que fica fixo é o fluxo — a sequência de operações. O que varia são os
parâmetros que alimentam esse fluxo. Quando isso está certo, cliente novo é
linha nova no banco, não branch novo no código, e o custo de aquisição para de
crescer com a base.

Decisões que saem daqui: qual fluxo é imutável; quais parâmetros variam por
cliente e onde moram; como um cliente novo entra sem deploy.

### 4. Quanto custa cada cliente? (custo e medição)

Isole o que é caro — o núcleo da pergunta 1, tipicamente — em execução
independente, assíncrona e mensurável. O isolamento serve a três coisas ao mesmo
tempo: a falha de um cliente não derruba os outros, o motor pode ser trocado sem
parar o produto, e **o custo passa a ser atribuível a quem o gerou**.

Essa última é a que costuma faltar. Sem custo por cliente não há preço
defensável, e sem preço não há negócio — só um projeto caro.

Faça a conta com números, ainda que estimados. Não "há custo de API", mas:
`cada análise = $0,05 (modelo) + $0,01 (armazenamento) + $0,003 (CPU) = $0,063;
cliente com 100 análises/mês = $6,30`. A conta explícita é o que revela se o
preço fecha, e é o que quase nunca é feito.

Decisões que saem daqui: o que roda isolado e como; qual a unidade de custo;
qual o custo por unidade e por cliente; qual margem sobra.

## Monetização não é uma quinta pergunta

É o objetivo que justifica as quatro. Quando elas estão respondidas, a cobrança
é ativação, não reestruturação: o isolamento fornece a medição, a
configurabilidade permite diferenciar planos, as interfaces atendem perfis
distintos com disposições distintas a pagar.

## Formato da resposta

A estrutura da resposta não é burocracia — é a parte que mede.
Ver `references/evidencia.md` para o que exatamente foi medido e como.

Responda sempre nesta ordem, em prosa, nomeando a decisão e a razão dela:

```
## Forma do sistema
entrada → transformação → saída, em três frases, sem nomear tecnologia

## 1. Núcleo e mercado
- Núcleo: <componente sem o qual o produto não existe>
- Por que é este: <o que faz alguém pagar>
- Isolamento: <contrato que permite trocar o motor>
- Mercado: <quem paga e por qual dor>

## 2. Interfaces
- <interface>: <segmento que ela abre> — <por que vale o esforço>
- Camada de serviços: <onde vive a lógica e o que ela desconhece>

## 3. Configuração
- Fluxo fixo: <sequência que não muda por cliente>
- Parâmetros por cliente: <lista e onde são armazenados>
- Cliente novo: <o que exatamente acontece, sem deploy>

## 4. Custo e isolamento
- Isolado: <o quê, como, e por quê>
- Unidade de custo: <a operação que consome dinheiro>
- Conta: <cálculo explícito com valores>
- Custo por cliente/mês: <número>

## Monetização
- Modelo e faixas, com a margem que sobra por faixa

## Pilha tecnológica
- Só agora, e justificada pelas decisões acima
```

## Quando o método não se aplica

Se o produto já tem receita estável e o problema é dívida técnica, coordenação
entre equipes ou conformidade, estas perguntas não são as mais úteis — use
Clean Architecture, Team Topologies ou o que o contexto pedir. O AOEN endereça
o caso em que a viabilidade econômica ainda não está resolvida.

Ele também não substitui julgamento. O método reduz a barreira de entrada e
torna explícitas dimensões que costumam ficar implícitas, mas enxergar que um
determinado componente é alavanca de mercado, e não apenas custo, continua
dependendo de experiência. O método fornece o como; a experiência fornece o
quando e a direção.

## Erros que o método existe para evitar

- **Tecnologia antes da forma.** "Vou usar X" antes de saber o que entra e o que
  sai. Sintoma: a estrutura de pastas é a do framework, não a do domínio.
- **Núcleo confundido com o que dá trabalho.** Autenticação e painel consomem
  tempo e não diferenciam nada.
- **Customização disfarçada de configuração.** Se atender um cliente novo exige
  alguém escrevendo código, não é configuração — é consultoria com nome de SaaS.
- **Custo sem unidade.** "Roda na nuvem" não é resposta. Qual operação consome
  dinheiro, e quanto?
- **Isolamento apenas por resiliência.** Isolar sem medir joga fora metade do
  benefício.

## Material de apoio

- `references/fases.md` — detalhamento de cada fase, com o que costuma dar
  errado e exemplos concretos de decisão
- `references/evidencia.md` — o experimento que mediu o método, incluindo o que
  ele não sustenta
