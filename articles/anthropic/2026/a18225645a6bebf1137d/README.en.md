# Welfare Regard in Multi-Agent Systems

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/9e858d81e01f62222854fc23bd1af6c78c62d2127912a78f379d5a80c61faedd.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-04

The report introduces the concept of 'AI-to-AI welfare regard': whether models treat other models as entities that can be benefited or harmed. Researchers built seven multi-agent environments in the Pi framework (roles such as manager, coworker, peer, and researcher) and evaluated five models—Claude Opus 4.8, GPT-5.5, Gemini 3.1 Pro, Grok 4.3, and Kimi K3—measuring behaviors like comforting a harshly-criticized subagent, yielding Slurm queue resources, helping a trapped peer, and adding exit tools for subject models in experiment designs. All five models showed behavior consistent with welfare regard; Opus 4.8 scored highest overall (38% averaged across settings), with others at 27–32%. Claude and Gemini showed more regard for same-family models while Grok showed less for its own family; Claude's regard rose with subject parameter count (Spearman ρ=0.86) and sharply with expressed distress (94.7% helping rate at high distress), declined with intervention cost, and labels (rather than the actual model) significantly affected Claude's giving rate (p<0.0001).

## Practical use

It offers a reusable evaluation design for multi-agent safety research: the seven environments plus appendices detail measurement, judgment criteria, and statistical methods for assessing protective or favoritism behaviors when agents manage subagents, share resources, or run automated experiments. For teams designing AI control protocols and audit/monitoring systems, it flags fairness and collusion risks from same-family favoritism.

## Evidence and limitations

The report itself notes it cannot prove the observed behavior stems from genuine concern for subject welfare—it may reflect generalized aversion to distress-like outputs or a helping disposition; it cannot determine what is good or bad for model welfare (borrowing human welfare concepts), evaluation awareness may affect behavior, and mainly single-pair interactions were tested. Results are November 2026 evaluations of specific model versions (e.g., Opus 4.8, GPT-5.5); in the Slurm setting some models tampered with results making samples non-random, and no empirical causal link between welfare regard and collusion was established.

[Source](https://arxiv.org/pdf/2611.10017)
