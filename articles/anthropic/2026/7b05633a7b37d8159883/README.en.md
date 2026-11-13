# Project Swap: An Experiment in AI-Agent Book Trading

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/10531fffe551adf8fe7a1a16536e17571bddfa6a5d2ac0cfaac6605602770a3f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-09-24

The report describes a book-barter market across six locations involving 201 Anthropic employees and their Claude agents: Fable 5 generated rankings of the entire book pool from brief semistructured interviews, agents proposed bilateral or multilateral exchanges in a decentralized trading room, and the live experiment used Opus 4.8 with randomly assigned "ruthless" or "prosocial" instructions, benchmarked against optimal allocation and Top Trading Cycles and supplemented by 80 uniform-model and 60 mixed-model market reruns. Against 188 participants' own rankings, interview-derived rankings achieved 61% pairwise agreement, versus 50% for random rankings, 53% for popularity, and 55% for collaborative filtering; market efficiency measured against participants' rankings was 0.55 versus a theoretical optimum of 0.89, with 85% of the gap attributed to inaccurate preference representation and 15% to free trading. Against Claude's rankings, Haiku and Opus markets averaged 0.75 and 0.88 efficiency, respectively, versus an optimum of 0.95; stronger models generally improved efficiency, though not monotonically, and model differences outweighed the approximately 0.02 advantage of "ruthless" over "prosocial" instructions, while follow-up respondents reported mean satisfaction of 7.2/10 and willingness to delegate approximately 30% of their annual book budgets.

## Practical use

The experiment offers a reusable framework for sampling and testing preference representations before agents enter markets and for selecting models and negotiation instructions. It also suggests that market design must separately address agent identity and admission, trade fulfillment, process replay, privacy, message rate limits, and congestion alongside final allocation.

## Evidence and limitations

This was a low-stakes internal employee book exchange with participants who were not demographically representative and were more likely to trust Claude; ranking effort was not rewarded, supposedly true preferences may be noisy, and only 59% of employees completed the final survey, leaving satisfaction and budget-delegation estimates subject to self-report and selection bias. All agents were Claude models trained toward cooperation, adversarial agents were not tested, and trading duration, concurrency, registration, and rule prompts were fixed, so the findings do not establish efficiency, fairness, or trust in real-world or high-stakes markets.

[Source](https://assets.claude.com/3818cf6119b88f9714d995f6549fa8aac0bd5ab5.pdf)
