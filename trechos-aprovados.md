# Trechos aprovados para o TCC

## 1. O AOEN é uma referência de arquitetura de software? (José, item 3)

Onde entra: Resultados e Discussão, em "Posicionamento na literatura".

O AOEN não se propõe como arquitetura de referência para sistemas em larga escala. É uma arquitetura de protótipo evolutivo: orienta a construção de um produto que ainda precisa provar que tem mercado, de modo que o protótipo possa se tornar o próprio produto, sem ser reconstruído.

## 2. Por que não há testes automatizados? O método serve mais para validar um negócio? (Diego, item 5)

Onde entra: Resultados e Discussão, logo após a Tabela 7.

O AOEN não prescreve testes automatizados, e os três projetos gerados com ele não os continham. Na fase de protótipo, a prioridade é validar o negócio, e é para essa fase que o método é mais adequado. Como o protótipo evolui até se tornar o produto, os testes passam a ser necessários antes de escalar. Foi o que ocorreu no Ratchet, que tem 38 testes automatizados e cuja passagem de ferramenta local para plataforma concentrou o esforço em testes.

## 3. Por que o AOEN teve resultado parecido com o de outra abordagem? (José, item 3)

Onde entra: Resultados e Discussão, no fim de "Teste de simetria de esquema", junto com a tabela do teste, que volta ao texto.

O AOEN obteve média 8,92, e um pedido sem nenhum framework, mas com as mesmas perguntas de negócio, obteve 8,80. A semelhança mostra que o ganho vem das perguntas, e não do nome do framework ou da divisão em fases. Com um formulário mais simples e menos específico, a média sem framework foi de 6,86. A contribuição do AOEN é, portanto, definir quais perguntas de negócio devem ser respondidas antes das escolhas técnicas.

## 4. O resultado veio do método, da experiência do autor ou da IA? (Diego, item 4)

Onde entra: Resultados e Discussão, no fim de "Teste de resultados".

Nos dois projetos desenvolvidos pelo autor, não é possível separar esses efeitos: entre os repositórios antigos e os atuais mudaram o método e a experiência do autor. A inteligência artificial acelerou a construção dos projetos recentes, mas as decisões de arquitetura foram do autor. A simulação reduz esse problema, porque todas as abordagens receberam as mesmas ideias e foram executadas pelo mesmo modelo, sem participação do autor nas respostas. Ainda assim, foi o autor quem escreveu as instruções e os critérios de avaliação, o que permanece como limitação.

## 5. O que foi tirado de cada sistema e como virou as quatro perguntas? (José, item 3)

Onde entra: Resultados e Discussão, em "Análise comparativa entre os projetos", no lugar da Tabela 4 atual.
Ajuste junto: em "Critérios de análise", trocar "critérios derivados das fases do framework AOEN", que deixa o raciocínio circular.

As quatro perguntas do AOEN surgiram das decisões que se repetiram nos dois sistemas, como mostra a tabela a seguir.

| No Ratchet | No MecArts | O que se repetiu | Pergunta gerada |
|---|---|---|---|
| Análise de chamados por IA | Processamento 3D | Um núcleo sem o qual o produto não existe | O que construir e para quem? |
| Terminal e web | Web e celular | Mais de uma interface sobre a mesma lógica | Onde está o usuário? |
| Configuração por equipe, no banco | Papéis de usuário flexíveis | Atender novos casos sem mudar o código | Como escalar clientes sem custo de engenharia? |
| IA em processo isolado por usuário | 3D em fila separada, com GPU sob demanda | Parte cara separada do restante | Quanto custa cada cliente e como não gastar à toa? |

Cada pergunta deu origem a uma fase do framework: núcleo, interfaces, configuração e isolamento.

## 6. Como as cem ideias foram geradas e como as três foram escolhidas? (José, item 2)

Onde entra: Material e Métodos, na Fase 2, logo depois do parágrafo das "cem ideias distintas".
Ajustes junto: ressalvar "integralmente reprodutível" e incluir na Declaração de uso de IA a geração das ideias, o sorteio das três e os 21 projetos de código.

As cem ideias foram geradas por inteligência artificial em abril de 2026 e usadas de forma idêntica em todas as abordagens. A lista está no repositório, mas a instrução usada para gerá-la não foi preservada. Para a geração de código, a própria ferramenta sorteou três ideias, sem interferência do autor. O registro desse sorteio não foi preservado. Para o teste de simetria, trinta ideias foram sorteadas por script, com semente registrada. Como são apenas três casos, os resultados com código ilustram a aplicação do método e não permitem generalização.

## 7. Teste em um novo cenário e pesquisas futuras (José, item 4; Diego, item 6)

Aprovado em 19/12/2026. Substitui a versão anterior, que dizia que o novo cenário não tinha sido testado.

### 7a. Onde entra: Resultados e Discussão, depois do "Teste de simetria de esquema", com a tabela abaixo.

Para verificar o AOEN em um novo cenário, foram geradas por IA 30 ideias de software fora do modelo SaaS, como jogos, software embarcado e sistemas internos. As propostas foram avaliadas duas vezes por outro modelo de linguagem, do mesmo fabricante, sem receber o nome da abordagem: a primeira só com notas e a segunda com justificativa para cada nota. Nas duas, o AOEN ficou acima do Architecture for Flow e do formulário simples, e não houve diferença detectável em relação ao pedido sem framework com formulário completo. O AOEN foi melhor em configurabilidade, múltiplas interfaces e núcleo diferenciador, e pior em coerência. Em custo, a nota foi menor na primeira avaliação e não houve diferença detectável na segunda. As justificativas apontaram contas que não fecham em cerca de um terço das propostas das três abordagens com formulário completo, o que indica um limite da IA que gerou os valores, e não de uma abordagem. O resultado reforça que a contribuição está nas perguntas de negócio.

Tabela (teste em novo cenário, 30 ideias, média dos nove critérios):

| Abordagem | Campos | Média, só notas | Média, com justificativa | AOEN menos a abordagem, com justificativa (IC 95%) |
|---|---|---|---|---|
| AOEN | 17 | 7,73 | 7,73 | – |
| Sem framework, formulário completo | 17 | 7,70 | 7,63 | +0,10 (−0,05 a +0,26) |
| Architecture for Flow nivelado | 17 | 6,96 | 6,90 | +0,83 (+0,65 a +1,01) |
| Sem framework, formulário simples | 10 | 6,56 | 6,84 | +0,89 (+0,70 a +1,07) |

Na primeira avaliação (só notas), as diferenças foram +0,03 (−0,13 a +0,20), +0,77 (+0,59 a +0,95) e +1,17 (+0,99 a +1,36), na mesma ordem.

### 7b. Onde entra: Conclusão, no lugar da frase atual de trabalhos futuros.

O teste em um novo cenário indicou que o resultado do AOEN se mantém fora do modelo SaaS, mas usou ideias geradas e avaliadas por IA. Para pesquisas futuras, em nível de mestrado ou doutorado, propõe-se aplicar o AOEN a produtos reais em fase de validação, com outros desenvolvedores e avaliadores independentes, e acompanhar se o protótipo consegue evoluir até o produto sem ser reconstruído.

### 7c. Onde entra: Material e Métodos, Fase 2, depois da descrição do teste de simetria. Aprovado em 19/12/2026.

**Teste em um novo cenário.** Para verificar o AOEN fora do modelo SaaS, foram geradas 30 ideias de software por um script que fez uma única chamada ao modelo Claude Sonnet 5, com cinco ideias de cada tipo: jogo digital, programa instalado, aplicativo de celular sem internet, ferramenta para desenvolvedores, software embarcado e sistema interno de uma organização. Todas as 30 foram usadas, sem escolha nem sorteio. Cada ideia foi submetida a quatro abordagens: o AOEN, o Architecture for Flow nivelado e as duas linhas de base sem framework do teste de simetria, com formulário completo e com formulário simples. Os prompts foram os mesmos das rodadas anteriores, com a troca de "produto SaaS" por "produto de software". As 120 propostas foram geradas pelo Claude Sonnet 5 e avaliadas pelo Claude Opus 5.5, com os mesmos nove critérios. O avaliador não recebeu o nome da abordagem, os nomes dos campos foram trocados por números e os nomes dos frameworks foram retirados do texto. O protocolo foi escrito antes da geração das ideias. A comparação principal foi a diferença entre o AOEN e a linha de base com formulário completo, pareada por ideia, com intervalo de confiança de 95%. Depois da primeira avaliação, que devolvia apenas as notas, as mesmas propostas foram avaliadas uma segunda vez, com uma justificativa para cada nota. As duas avaliações são relatadas.

O teste tem três limitações. As ideias, as propostas e as notas foram produzidas por IA. O avaliador é um modelo diferente do gerador, mas do mesmo fabricante. E o vocabulário de cada abordagem continua no texto avaliado, de modo que o avaliador pode reconhecer alguma delas.

### Ajustes que este texto pede em outros lugares

- Numeração: a tabela nova desloca as tabelas seguintes.
- Declaração de uso de IA: incluir a geração das 30 ideias e as duas avaliações deste teste.
- Dados e scripts: pasta `teste-novo-cenario` (protocolo, ideias, script de geração, respostas, notas e justificativas). Copiada em 19/12/2026 para a pasta local do repositório `aoen-experiment`, ainda sem commit e sem publicação no GitHub. A frase em "Disponibilidade de dados" do TCC só vale depois de publicar.
- Não comparar estas médias com as do TCC (8,92 e 8,80): avaliador e ideias são outros.

## 8. Literatura recente (Diego, item 3)

Introdução, antes do parágrafo "Este trabalho propõe o AOEN":

Startups de software costumam construir um protótipo inicial e refiná-lo ao longo do tempo, em uma abordagem de prototipação evolutiva, mas a rapidez inicial é contrabalançada pela necessidade de reestruturar o produto antes de crescer (Giardino et al., 2016). Bjarnason (2021) observou que protótipos são usados para testar ideias e validar a viabilidade de mercado. O AOEN atua nesse ponto: orienta decisões que reduzam a reconstrução posterior.

Material e Métodos, Fase 2, junto do parágrafo sobre o papel dos modelos de linguagem:

O uso de inteligência artificial generativa em arquitetura de software concentra-se nas etapas iniciais do desenvolvimento, e ainda faltam formas sólidas de avaliar seus resultados (Esposito et al., 2026). Dhar et al. (2024) verificaram que modelos de linguagem geram decisões de arquitetura relevantes, mas abaixo do desempenho humano. Zheng et al. (2023) mostraram que modelos usados como avaliadores se aproximam do julgamento humano, embora possam favorecer respostas longas ou produzidas por eles mesmos.

Referências a acrescentar (dados conferidos; formato a ajustar ao manual):

- Bjarnason, E. 2021. Prototyping practices in software startups: initial case study results. In: IEEE 29th International Requirements Engineering Conference Workshops, 2021, Notre Dame, IN, USA. p. 206-211.
- Dhar, R.; Vaidhyanathan, K.; Varma, V. 2024. Can LLMs generate architectural design decisions? An exploratory empirical study. In: IEEE 21st International Conference on Software Architecture, 2024. p. 79-89.
- Esposito, M.; Li, X.; Moreschini, S.; Ahmad, N.; Cerny, T.; Vaidhyanathan, K.; Lenarduzzi, V.; Taibi, D. 2026. Generative AI for software architecture: applications, challenges, and future directions. Journal of Systems and Software 231: 112607.
- Giardino, C.; Paternoster, N.; Unterkalmsteiner, M.; Gorschek, T.; Abrahamsson, P. 2016. Software development in startup companies: the greenfield startup model. IEEE Transactions on Software Engineering 42(6): 585-604.
- Zheng, L.; Chiang, W.L.; Sheng, Y.; Zhuang, S.; Wu, Z.; Zhuang, Y.; Lin, Z.; Li, Z.; Li, D.; Xing, E.P.; Zhang, H.; Gonzalez, J.E.; Stoica, I. 2023. Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. Advances in Neural Information Processing Systems 36: 46595-46623.
