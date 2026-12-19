# Teste do AOEN em um novo cenário

Estudo complementar, feito na revisão do trabalho (dezembro de 2026). Não substitui a rodada v4 nem o teste de simetria.

- 30 ideias de software fora do modelo SaaS, geradas por IA, 5 de cada um de 6 tipos.
- 4 abordagens: AOEN, Architecture for Flow nivelado e duas linhas de base sem framework (formulário completo e simples). Os prompts vêm de `experimento_aoen.py` e `simetria.py`, com a troca de "produto SaaS" por "produto de software".
- Gerador: claude-sonnet-5. Avaliador: claude-opus-5-5, sem receber o nome da abordagem.
- Duas avaliações das mesmas 120 propostas: só notas e, depois, com justificativa para cada nota.

O desenho, a análise e o motivo da segunda avaliação estão em `PROTOCOLO.md`.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `PROTOCOLO.md` | Protocolo, escrito antes da geração das ideias, e o adendo da segunda avaliação |
| `gerar_ideias.py` | Script que gerou as 30 ideias |
| `geracao_ideias.jsonl` | Pedido, modelo, data e resposta original da geração das ideias |
| `ideias_novo_cenario.json` | As 30 ideias |
| `rodar_teste.py`, `comum.py` | Execução e análise do teste |
| `resultados/` | 120 propostas (`gen_*`), 120 avaliações só com notas (`eval_*`) e o registro de cada chamada |
| `resultados_justificado/` | 120 avaliações com justificativa e o registro de cada chamada |
| `resultado.json`, `resultado_justificado.json` | Médias, diferenças e intervalos de cada avaliação |
| `justificativas_custo_coerencia.txt` | Justificativas dos critérios de custo e coerência, por abordagem |

## Como conferir

    python3 rodar_teste.py --conferir                # mostra os prompts
    python3 rodar_teste.py --analisar                # primeira avaliação
    python3 rodar_teste.py --justificar --analisar   # segunda avaliação

Esses comandos só leem os arquivos gravados. Gerar ou avaliar de novo exige o Claude CLI autenticado em Linux ou WSL, e os números variam entre execuções.

O teste foi executado com estes scripts fora do repositório. Ao trazê-los para cá, a única mudança foi o caminho padrão do repositório em `comum.py`.
