# Open-Endedness is Essential for Artificial Superhuman Intelligence

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/40b1f56033d9b9c2ad82d2aa9dcd2123af637fc2de7e88c96b9dc93477a643a1.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-06-06

A Google DeepMind position paper (ICML 2024) arguing that scaling foundation model training on static internet data alone cannot reach ASI, and that open-endedness is a necessary property of any ASI. It formalizes open-endedness relative to an external observer's statistical model: a system is open when its sequence of artifacts is both novel (future artifacts always less predictable) and learnable (longer histories make artifacts more predictable). The paper applies this definition to AlphaGo (open to humans but narrow in domain), AdA (novelty plateauing after about a month), POET (limited by environment parameterization), and contemporary foundation models (fixed data distributions make them not open). Section 3 proposes four paths to open-ended foundation models—RL exploration, self-improvement, task generation, and evolutionary algorithms (e.g., FunSearch, Eureka); Section 4 discusses five categories of safety risks, including AI creation and agency, human understanding and steering, societal adaptation, and emergence risks.

## Practical use

Useful for understanding a formalized framework of open-endedness and concrete research directions combining evolutionary algorithms, automated curricula, and self-improvement loops with foundation models. The safety section provides a checklist for human oversight, controllability, and societal impact when designing open systems.

## Evidence and limitations

This is a position paper, not experimental research: claims about ASI are opinions and speculation, and the open-endedness definition depends on the observer's choice and requires a pre-fixed loss function. Cited results such as AdA's novelty plateau and FunSearch's mathematical discoveries come from their original papers under specific conditions.

[Source](https://arxiv.org/pdf/2406.04268v1)
