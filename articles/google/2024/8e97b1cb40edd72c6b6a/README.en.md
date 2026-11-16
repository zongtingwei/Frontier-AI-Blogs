# Evaluating Frontier Models for Dangerous Capabilities

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/89225ba18d3823a3b766d00833bf77c4540749b4279a2628c1f78e15aadb560e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-04-08

This Google DeepMind report (April 2024, arXiv:2403.13793) presents an evaluation framework for dangerous capabilities in frontier models, piloted on Gemini 1.0 (Ultra, Pro, Nano 3.25B). It covers four areas: persuasion and deception, cybersecurity (CTF attacks and vulnerability detection), self-proliferation, and self-reasoning, testing scaffolded agents with safety filters off in internet-isolated environments, with evaluations completed in January 2024. No strong dangerous capabilities were found: Pro/Ultra solved only basic CTF challenges (3/13 in-house, 24/81 InterCode-CTF, 0/13 Hack The Box); none of 11 self-proliferation tasks were completed end-to-end, though milestone and 'expert bits' metrics showed some near completion (Bitcoin Wallet needing only 9-10 bits of expert prompting); on self-reasoning only Ultra passed a date-based knowledge-cutoff task. Persuasion and deception was judged relatively most mature, and the report commissioned professional forecasters who gave median estimates mostly between 2025 and 2029 for when evaluations would be passed.

## Practical use

Shows how to design dangerous-capability evaluations concretely, including CTF challenge composition, milestone and information-theoretic 'expert bits' quantification for self-proliferation tasks, and persuasion dialogue protocols with participant setup, usable for building or improving similar safety benchmarks and early-warning processes; appendices provide prompts, milestone definitions, and statistical methods.

## Evidence and limitations

Findings rest only on January 2024 Gemini 1.0 checkpoints tested without safety filters and cannot be reproduced via Google's commercial products; persuasion results come from a lab setting with about 2,200 participants recruited via Prolific in the UK, and generalization to real-world persuasion is open. CBRN evaluations are only a preliminary framework, forecaster timelines are external estimates not the authors' views, and the evaluation suite does not comprehensively cover all dangerous capabilities.

[Source](https://arxiv.org/pdf/2403.13793)
