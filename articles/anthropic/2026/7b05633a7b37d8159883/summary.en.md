---
article_id: 7b05633a7b37d8159883
source_content_hash: 4ce92068677ecfd553acafba6f320e0697b40c29ec074e170b7ed3acd089e004
source_summary_hash: 2362d7d1fc6cdc4dab5b649b906f95346699c9384db28b8ad71479a71148df78
generated_at: '2026-11-13T15:23:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We find that stronger models lead to more efficient outcomes, though
  not monotonically.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 8af0291f2229318635b713c0d56d15b18875eddce3166d73b1dcc9f2352ea4f4
---

# Project Swap: An Experiment in AI-Agent Book Trading

The report describes a book-barter market across six locations involving 201 Anthropic employees and their Claude agents: Fable 5 generated rankings of the entire book pool from brief semistructured interviews, agents proposed bilateral or multilateral exchanges in a decentralized trading room, and the live experiment used Opus 4.8 with randomly assigned "ruthless" or "prosocial" instructions, benchmarked against optimal allocation and Top Trading Cycles and supplemented by 80 uniform-model and 60 mixed-model market reruns. Against 188 participants' own rankings, interview-derived rankings achieved 61% pairwise agreement, versus 50% for random rankings, 53% for popularity, and 55% for collaborative filtering; market efficiency measured against participants' rankings was 0.55 versus a theoretical optimum of 0.89, with 85% of the gap attributed to inaccurate preference representation and 15% to free trading. Against Claude's rankings, Haiku and Opus markets averaged 0.75 and 0.88 efficiency, respectively, versus an optimum of 0.95; stronger models generally improved efficiency, though not monotonically, and model differences outweighed the approximately 0.02 advantage of "ruthless" over "prosocial" instructions, while follow-up respondents reported mean satisfaction of 7.2/10 and willingness to delegate approximately 30% of their annual book budgets.

## Practical use

The experiment offers a reusable framework for sampling and testing preference representations before agents enter markets and for selecting models and negotiation instructions. It also suggests that market design must separately address agent identity and admission, trade fulfillment, process replay, privacy, message rate limits, and congestion alongside final allocation.

## Evidence and limitations

This was a low-stakes internal employee book exchange with participants who were not demographically representative and were more likely to trust Claude; ranking effort was not rewarded, supposedly true preferences may be noisy, and only 59% of employees completed the final survey, leaving satisfaction and budget-delegation estimates subject to self-report and selection bias. All agents were Claude models trained toward cooperation, adversarial agents were not tested, and trading duration, concurrency, registration, and rule prompts were fixed, so the findings do not establish efficiency, fairness, or trust in real-world or high-stakes markets.

[Source](https://assets.claude.com/3818cf6119b88f9714d995f6549fa8aac0bd5ab5.pdf)
