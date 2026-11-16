# Appendix to "Project Swap: What happens when agents trade for us?"

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/5b6eaaccef4c22f708f5c9c30123a19ba4933a6dd1d0db30da80af8e8c5799a5.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-09-24

This appendix to the Project Swap experiment describes the system design and evaluation methods for having AI agents negotiate book swaps on behalf of employees. The live activity ran 6 times (once per office across five offices plus Dublin, with Dublin excluded from analysis), and 200 simulated reruns used the same participant pools with varied random seeds, models, or instructions. Each agent represented one participant, holding their contributed books and matching their preferences from private interviews, proposing two-way swaps or three-plus-person rotations via a public message board, sending at most one message and executing one trade action per wake-up while keeping private memory notes; proposal terms froze at submission, and acceptance was voided if the book had already changed hands. Agents were randomly assigned to "ruthless" or "prosocial" instruction conditions. Post-experiment, ground-truth rankings were collected (188 of 198 participants submitted, covering 8,040 within-individual book pairs) along with an endline survey weeks later (117 respondents). The appendix also lists 16 negotiation strategies derived from bottom-up clustering (grouped into pressure, pitch, and structure categories), with Sonnet performing binary classification of each floor's agent messages.

## Practical use

Useful for understanding the full technical implementation of a multi-agent negotiation experiment: agent wake-up mechanics, proposal freezing and voiding rules, tool interfaces, memory design, the two adversarial instruction texts, and the specific procedures for post-hoc surveys and strategy classification, enabling replication or design of similar multi-agent market experiments.

## Evidence and limitations

This is a design and methods appendix with no main results data, and the Dublin run was excluded from analysis. Strategy classification was auto-labeled by Sonnet and may contain errors; survey and ranking data are self-reported and limited to specific office participants, so findings cannot be generalized to consumer agent effects broadly.

[Source](https://assets.claude.com/7dcd7d8de6e132048f391f5201439c5e11b9fb2c.pdf)
