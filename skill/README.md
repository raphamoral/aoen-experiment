# AOEN — business-strategy-driven architecture skill

A Claude skill that derives software architecture decisions from four business
questions, instead of starting from the choice of technology.

> What is the differentiating core? Where is the user? What scales through
> configuration? How much does each customer cost?

## Why it exists

Established architecture frameworks are good at structuring code, but they do
not address whether the product is economically viable. That is fine when
someone has already made sure the product pays for itself — and it is exactly
what is missing when the product is new, the team is small and money is tight.

This was measured: in an experiment with 100 product ideas and seven
approaches, questioning Clean Architecture in depth using its own vocabulary
produced architectures scoring 7.14, while a neutral prompt that only asked
business questions scored 8.80. That is not a flaw in Clean Architecture — it
simply addresses something else.

The data lives in this repository (see the [root README](../README.md)), and a
full account of what the experiment supports **and what it refutes** is in
[`aoen/references/evidencia.md`](aoen/references/evidencia.md).

## Installation

```bash
git clone https://github.com/raphamoral/aoen-experiment
cp -r aoen-experiment/skill/aoen ~/.claude/skills/
```

Claude will then offer the skill automatically whenever you discuss the
architecture of a new product, multi-tenancy, cost per customer or "how should
I structure this?". You can also invoke it by name (`/aoen`).

> **Language note:** the skill content (`SKILL.md` and `references/`) is
> written in Portuguese. Claude reads it fine and will answer in the language
> you use.

## The four questions

Before any question, describe the system's **shape** — input → transformation
→ output — in three sentences, without naming any technology.

1. **Value — what to build and for whom?** Identify the *core*: the component
   without which the product ceases to exist (what makes someone pay, not what
   takes the most work). Isolate it behind a contract so the engine can be
   swapped.
2. **Reach — where is the user?** Each interface (CLI, web, mobile, API) is an
   entry point to a market segment, not a technical convenience. Business logic
   must live in a service layer that does not know who is calling it.
3. **Scale — what scales through configuration?** The flow is fixed; the
   parameters vary per customer. A new customer should be a new row in the
   database, not a new branch in the code.
4. **Cost and measurement — how much does each customer cost?** Run the
   expensive part in isolated, asynchronous, measurable execution so cost is
   attributable to whoever generated it. Do the math with numbers, e.g.
   `analysis = $0.05 (model) + $0.01 (storage) + $0.003 (CPU) = $0.063;
   100 analyses/month = $6.30 per customer`.

**Monetization is not a fifth question** — it is the goal that justifies the
four. Once they are answered, billing is activation, not restructuring.

## What it produces

A structured architectural decision, always in this order:

```
## System shape        input → transformation → output, no technology
## 1. Core and market  core, why it is the core, isolation contract, market
## 2. Interfaces       each interface and the segment it opens; service layer
## 3. Configuration    fixed flow, per-customer parameters, onboarding without deploy
## 4. Cost and isolation  what is isolated, unit of cost, explicit math, cost/customer/month
## Monetization        model and tiers, with the margin left per tier
## Tech stack          only now, justified by the decisions above
```

The cost-per-customer math is the part that is almost never done and the one
that changes the design the most.

## When not to use it

If the product already has stable revenue and the problem is technical debt,
coordination between teams or compliance, these questions are not the most
useful ones — use Clean Architecture, Team Topologies or whatever the context
calls for. AOEN addresses the case where economic viability is still
unresolved. It also does not replace judgment: the method provides the *how*;
experience provides the *when* and the direction.

## Honesty about the effect

The same experiment that supports the method also exposed its limit. A
follow-up study leveled every arm to the same 17-field response form:

| Arm | Fields | Mean |
|---|---|---|
| AOEN | 17 | 8.92 |
| **No framework, rich form** | **17** | **8.80** |
| Architecture for Flow (leveled) | 17 | 8.09 |
| Clean Architecture (leveled) | 17 | 7.14 |
| No framework, simple form | 10 | 6.86 |

**The form is worth 1.95 points. The method, beyond the form, is worth 0.11.**
A prompt that asks the same questions **without ever mentioning the method**
scores practically the same. What works is the questions and the structure of
the answer, not the name.

This skill is exactly that: the questions and the structure. If you prefer to
write them yourself, the effect should be the same — and this repository has
everything you need to verify it.

## Contents

```
skill/
└── aoen/
    ├── SKILL.md                 # the method and the required answer format
    └── references/
        ├── fases.md             # each question in detail, common mistakes, examples
        └── evidencia.md         # what was measured, including what it does not support
```

## Origin

Developed from the MBA thesis *AOEN: arquitetura orgânica orientada a
estratégia de negócio aplicada a projetos SaaS* (Raphael Moral Piazera, MBA in
Software Engineering, USP/Esalq, 2026).

## License

MIT — see [LICENSE](../LICENSE).
