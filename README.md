# AOEN Experiment — replication package

**English** · [Português](README.pt-BR.md)

A controlled comparison of seven architectural approaches applied to the same
100 SaaS product ideas, through **in silico simulation** with language models.

This repository contains everything needed to rerun the experiment and
reproduce the published numbers: the ideas, the prompts, the evaluation rubric,
the scripts, the raw results and the generated projects.

It accompanies the MBA thesis *"AOEN: arquitetura orgânica orientada a
estratégia de negócio aplicada a projetos SaaS"* (AOEN: organic architecture
driven by business strategy applied to SaaS projects) by Raphael Moral Piazera,
MBA in Software Engineering, USP/Esalq.

The full history of the runs — what was executed, what failed and why each file
exists — is in [HISTORICO.md](HISTORICO.md) (Portuguese).

The ready-to-install **AOEN skill for Claude** is in [`skill/`](skill/README.md).

> Most code identifiers, file names and the skill content are in Portuguese.
> Numbers below use a decimal point; the Portuguese README uses a decimal comma.

---

## Results of the valid run (v4)

100 ideas × 7 approaches = 700 generations and 700 evaluations, 9 criteria per
evaluation = **6,300 data points, 100% coverage**.

| # | Approach | Overall mean |
|---|---|---|
| 1 | **AOEN** | **8.91** |
| 2 | Architecture for Flow | 8.19 |
| 3 | Evolutionary Architecture | 8.05 |
| 4 | Twelve-Factor App | 7.84 |
| 5 | No framework (control) | 7.69 |
| 6 | Hexagonal Architecture | 7.61 |
| 7 | Clean Architecture | 7.20 |

In the paired comparison over the same 100 ideas, AOEN beats each of the other
approaches in at least 97 of the 100 cases.

Model: `claude-sonnet-5`, pinned by id (not by alias), for both generation and
evaluation. Each artifact records the model and the hash of the prompt that
produced it.

**Reference file:** `experimento/consolidated_v4.json`
**Raw artifacts:** `experimento/results_v4/` (700 `idea_*.json` + 700 `eval_*.json`)

---

## Known limitations

Stated here because they are verifiable in this repository, and omitting them
would be worse than the flaw itself.

**1. The prompts are not symmetric.** The AOEN prompt has 3,833 characters
versus an average of 1,176 for the six competitors — a 3.3 to 1 ratio — and
explicitly mentions **eight of the nine criteria** in the rubric, while the
competitors mention three to five. Part of the observed advantage may come from
the prompt instructing the model to address precisely what the evaluator
scores, rather than from the framework being superior. **This limitation was
measured**, not just stated: see *Schema symmetry study* below. The result is
that the response form accounts for about nine tenths of the observed gap. The
origin of the rubric — built by the same researcher who proposes the framework —
remains uncontrolled.

**2. The evaluation is not blind.** `PROMPT_AVALIADOR` tells the evaluator the
name of the approach that generated the proposal
(`Proposta (abordagem: {abordagem})`). Labels such as "no framework" may create
expectations before reading. Blinding the labels is the first improvement for a
replication.

**3. Generator and evaluator are the same model**, albeit in separate runs.
Systematic agreement between the two roles cannot be ruled out. Using an
evaluator from a different model family is the second improvement.

**4. Language models are stochastic.** Reruns produce numerical variation. For
comparability, use the same model id, the prompts versioned here and the same
set of ideas.

---

## Schema symmetry study

Run v4 has a known asymmetry: the AOEN prompt required 17 response fields, ten
of them mapping to rubric criteria and with worked calculation examples, while
the competitors required 10 to 13 fields, with 3 to 4 mappings and rhetorical
questions instead of examples. That run alone cannot separate the framework's
contribution from the form's contribution.

The test levels **upward**: each competitor received 17 fields in the canonical
vocabulary of its own source (Martin, Cockburn, Wiggins, Ford, Kaiser), plus the
same demanding generic tail as AOEN. Two no-framework control arms complete the
design. 30 ideas sampled with a fixed seed; the AOEN arm reuses the v4 answers
for the same ideas.

| Arm | Fields | Mean |
|---|---|---|
| AOEN (main run) | 17 | **8.92** |
| **No-framework baseline, rich schema** | 17 | **8.80** |
| Architecture for Flow, leveled | 17 | 8.09 |
| Evolutionary Architecture, leveled | 17 | 8.00 |
| Hexagonal Architecture, leveled | 17 | 7.67 |
| Twelve-Factor App, leveled | 17 | 7.47 |
| Clean Architecture, leveled | 17 | 7.14 |
| No-framework baseline, simple schema | 10 | 6.86 |

**Three findings.**

1. Leveling did not help the competitors: changes ranged from +0.07 to −0.36
   points. Richly questioned Clean Architecture (7.14) sits 1.66 below a neutral
   prompt that merely asks business questions (8.80). Questioning in depth about
   entities, ports or factors does not produce business-driven decisions.

2. AOEN kept first place and beat the five frameworks in **30 of 30** ideas,
   with all of them equally questioned. Its advantage over them was not an
   artifact of the form.

3. **The form is worth 1.95 points; the framework is worth 0.11.** The
   no-framework baseline rose from 6.86 to 8.80 just by receiving the rich
   schema, and the gap between it and AOEN is 0.11, with AOEN winning 16 of 30
   ideas.

**Interpretation.** About nine tenths of the distance between AOEN and the
average of the competing approaches comes from the structure of the required
answer, not from the framework's apparatus. What produces business-driven
architecture is prescribing the questions — differentiating core, market reach,
per-customer variation, isolation and cost — not the naming or the sequencing in
phases. Per criterion, AOEN only pulls noticeably ahead of the baseline in
evolution (+0.77) and configurability (+0.63).

**Caveat.** The baseline's rich schema was built from the same dimensions AOEN
prescribes, without its naming. The test therefore compares the framework with
an anonymous version of itself, and the tie can be read as evidence that the
dimensions *are* the contribution.

Files: `simetria.py` (prompts and the derivation of each field), `ablacao.py`
(subsample and generic schema), `experimento/results_simetria/` (420 artifacts),
`experimento/consolidated_simetria.json` (210 evaluations, 100% coverage).

```bash
python runner.py --prompts simetria --workers 10 \
  --results experimento/results_simetria \
  --ideias "$(python -c 'from ablacao import IDEIAS_ABLACAO as I; print(",".join(map(str,I)))')"
```

---

## Earlier runs (preserved, do not cite)

The files below come from earlier runs and are kept for transparency. **None of
them supports the published numbers.** The chronological account of each one is
in [HISTORICO.md](HISTORICO.md).

| File | What it is | Why not to use it |
|---|---|---|
| `experimento/consolidated.json` | April 2026 run | 700 records, but only **147 valid evaluations** (ideas 0–20). The other 553 are `{"scores": {"raw_response": "ERROR: "}}`, caused by the CLI rate limit around idea 21. The script at the time saved the error as an artifact and skipped it on resume, so the failure went unnoticed. |
| `experimento/consolidated_v2.json` | partial run | 22 ideas |
| `experimento/consolidated_v2_full.json` | partial run | AOEN with 100 ideas, competitors with 22 — unbalanced comparison |
| `experimento/consolidated_v3_specialists.json` | panel of 10 specialists | different design (score per criterion and per persona), uneven coverage across arms |
| `experimento/results/` | April run artifacts | contains the `ERROR:` records |

The current `runner.py` refuses to consolidate an incomplete set and names every
gap — it was written precisely to prevent this from happening again.

---

## Prerequisites

- Python 3.11+
- Authenticated Claude CLI (`npm i -g @anthropic-ai/claude-code`, then `claude login`)
- `matplotlib` and `numpy` for the figures

Approximate cost of a full run: ~4M content tokens (1,400 calls), 4 to 6 hours
depending on parallelism and account limits.

---

## Reproduce

```bash
# current state
python runner.py --status --results experimento/results_v4

# estimate before spending
python runner.py --dry-run

# full run (resumable)
python runner.py --workers 8 --results experimento/results_v4

# consolidate (refuses if there is any gap)
python runner.py --consolidate --results experimento/results_v4 --out consolidated_v4.json

# figures
python gerar_figuras_v4.py          # overall mean, radar, criteria
python gerar_figuras_restantes.py   # phases, efficiency, decisions, business×technical, positioning
```

`runner.py` is resumable: it validates each artifact before writing, never
writes an invalid result, backs off and retries on usage limits and, if the
limit persists, stops after saving a checkpoint. Running the same command picks
up where it left off. Stop it with `Ctrl+C` or by creating a `STOP` file in the
folder.

Audit trail: `experimento/results_v4/_attempts.jsonl` (one line per attempt) and
`_state.json` (checkpoint).

---

## Structure

```
experimento_aoen.py          100 ideas, 7 approach prompts, PROMPT_AVALIADOR
runner.py                    resumable runner (recommended)
simetria.py                  prompts for the schema symmetry study
ablacao.py                   30-idea subsample and generic schema
HISTORICO.md                 chronology of runs, failures and fixes
run_experiment.py            original runner (historical; see earlier runs)
legado/                      old chart scripts with hard-coded values — do not use
gerar_figuras_v4.py          figures from consolidated_v4.json
gerar_figuras_restantes.py   remaining figures
experimento/
  ideias.json                the 100 ideas
  config.json                approaches, criteria, counts
  consolidated_v4.json       REFERENCE RESULT
  consolidated_simetria.json schema symmetry study result
  results_simetria/          schema symmetry study artifacts
  results_v4/                raw artifacts + attempt log
pocs/                        21 generated projects (3 ideas × 7 approaches)
gerar_pocs.py                generator for the projects above
figuras-revisao/             figures numbered as in the thesis
skill/                       the AOEN skill for Claude, ready to install
```

The code metrics for the 21 projects (Tables 7 to 9 of the thesis) were
extracted from `pocs/`, which is included in full.

---

## What is not here

The thesis's qualitative case study (Phase 1) analyzes two of the author's
product projects. **Their source code is not part of this repository**, since
they are commercial software in production:

- **Ratchet** — automated support-ticket diagnosis platform:
  <https://myratchet.com>
- **MecArts** — engineering marketplace with three-dimensional processing

The thesis's claims about these projects rely on commit history, repository
metrics and configuration files. A researcher without access to those
repositories cannot audit them independently — a limitation recorded in the
Threats to Validity section of the thesis.

---

## License

Code: MIT (see `LICENSE`).
Data (ideas, prompts, results, evaluations): CC BY 4.0.

When reusing, cite the work and state the model version used — results are not
comparable across different models.
