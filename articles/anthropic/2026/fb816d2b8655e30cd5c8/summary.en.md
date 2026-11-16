---
article_id: fb816d2b8655e30cd5c8
source_content_hash: 970fdbfb8f7aa69ad8f2d0b7d757ddc52859912ea0c4c20ba90bdfdbdac98cc3
source_summary_hash: 18e86a860ad61f49ae9750107b215984b127207513ea4114519d0d308226f58b
generated_at: '2026-11-16T15:49:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The remaining 200 floors are simulated reruns of the same five pools
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: e6253be4e27614197302d3e5b63ea6779f3ac8c919d45382e58c406096693766
---

# Appendix to "Project Swap: What happens when agents trade for us?"

This appendix to the Project Swap experiment describes the system design and evaluation methods for having AI agents negotiate book swaps on behalf of employees. The live activity ran 6 times (once per office across five offices plus Dublin, with Dublin excluded from analysis), and 200 simulated reruns used the same participant pools with varied random seeds, models, or instructions. Each agent represented one participant, holding their contributed books and matching their preferences from private interviews, proposing two-way swaps or three-plus-person rotations via a public message board, sending at most one message and executing one trade action per wake-up while keeping private memory notes; proposal terms froze at submission, and acceptance was voided if the book had already changed hands. Agents were randomly assigned to "ruthless" or "prosocial" instruction conditions. Post-experiment, ground-truth rankings were collected (188 of 198 participants submitted, covering 8,040 within-individual book pairs) along with an endline survey weeks later (117 respondents). The appendix also lists 16 negotiation strategies derived from bottom-up clustering (grouped into pressure, pitch, and structure categories), with Sonnet performing binary classification of each floor's agent messages.

## Practical use

Useful for understanding the full technical implementation of a multi-agent negotiation experiment: agent wake-up mechanics, proposal freezing and voiding rules, tool interfaces, memory design, the two adversarial instruction texts, and the specific procedures for post-hoc surveys and strategy classification, enabling replication or design of similar multi-agent market experiments.

## Evidence and limitations

This is a design and methods appendix with no main results data, and the Dublin run was excluded from analysis. Strategy classification was auto-labeled by Sonnet and may contain errors; survey and ranking data are self-reported and limited to specific office participants, so findings cannot be generalized to consumer agent effects broadly.

[Source](https://assets.claude.com/7dcd7d8de6e132048f391f5201439c5e11b9fb2c.pdf)
