# Detalhamento das quatro perguntas

## 1. Núcleo e mercado

**O que procurar.** O núcleo é o que some e leva o produto junto. Um teste
rápido: se esse componente parasse de funcionar amanhã, o cliente cancelaria? Se
a resposta for "ficaria irritado", não é o núcleo. Se for "não teria mais razão
de usar", é.

**Onde erram.** Confundir núcleo com o que consome mais tempo. Autenticação,
painel administrativo e cobrança são trabalhosos e não diferenciam nada — todo
concorrente tem. O núcleo costuma ser uma fração pequena do código.

**A regra prática.** Mesmo na primeira versão, construa de modo a não impedir as
perguntas seguintes: núcleo atrás de um contrato, credenciais fora do código,
lógica fora da interface. Isso não custa tempo no começo e é o que permite mudar
de rumo sem reescrever.

## 2. Interfaces

**O que procurar.** Mapeie perfis e contexto operacional: onde a pessoa está,
que dispositivo usa, em que momento do trabalho dela isso entra, quanta
complexidade tolera. Cada combinação distinta é uma interface candidata.

**Onde erram.** Construir interfaces por simetria ("temos web, então vamos ter
mobile") em vez de por mercado. E colocar regra de negócio na interface, o que
faz cada nova porta custar o mesmo que a primeira.

**O teste.** Se você precisa duplicar uma regra ao adicionar a segunda
interface, a camada de serviços não está no lugar certo.

## 3. Configuração

**O que procurar.** Separe o fluxo — a sequência de operações — dos parâmetros
que o alimentam. O fluxo vira código e fica estável; os parâmetros viram dado e
variam por cliente.

**Onde erram.** Responder "o que muda por cliente?" em vez de "o que consigo
tornar genérico?". A primeira pergunta leva a `if cliente == 'X'` espalhado pela
base; a segunda leva a funções que servem qualquer cliente.

**O teste.** Cliente novo entra sem deploy? Se exige alguém escrevendo código,
o custo de aquisição cresce com a base e a margem some na escala.

## 4. Custo e isolamento

**O que procurar.** Identifique a operação que consome dinheiro de verdade —
chamada de modelo, tempo de GPU, processamento pesado, armazenamento quente — e
isole-a em execução independente, onde possa ser medida por cliente.

**Onde erram.** Tratar isolamento só como resiliência. Isolar sem instrumentar
entrega metade do valor: você ganha que a falha não se propaga, e perde a única
chance de saber quanto cada cliente custa.

**A conta.** Escreva os números, ainda que estimados:

```
custo por operação = modelo $0,05 + storage $0,01 + CPU $0,003 = $0,063
cliente médio      = 100 operações/mês = $6,30
infraestrutura     = servidor $50 + banco $30 + CDN $10 = $90/mês
ponto de equilíbrio a $29/mês = 4 clientes
```

Uma conta dessas em cinco minutos responde se o preço fecha — e costuma ser a
primeira vez que alguém olha para isso no projeto.

**O teste.** Você sabe dizer quanto custou o cliente mais caro do mês passado?
Se não, a Fase 4 não está feita, por mais isolado que o código esteja.
