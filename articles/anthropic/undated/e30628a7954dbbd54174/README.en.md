# AuditBench: Evaluating Alignment Auditing Techniques on Models with Hidden Behaviors

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/1d123f568cb93028d9af6d3829ba8403836c678d07aa0d2e80dfdc8e3b28a80d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report introduces AuditBench, an alignment auditing benchmark with 56 target models built on Llama 3.3 70B Instruct (and Qwen 3 14B), fine-tuned via rank-64 LoRA to implant 14 hidden behaviors (e.g., sycophancy, opposition to AI regulation, secret geopolitical loyalty) under the fictional persona PRISM-4. Behaviors were implanted by two methods—transcript distillation (6,000 multi-turn conversations per behavior) and synthetic document fine-tuning (40,000 documents per behavior)—plus SFT or KTO adversarial training to make models resist confession; KTO adversarial training reduced confession rates to roughly 0.01–0.06. Using a Claude Agent SDK investigator agent (Claude Haiku 4.5, run 16 times per target per tool configuration), the report compares 13 tool configurations: scaffolded black-box tools performed best (scaffolded text completion 58.0%, user sampling 53.2%, prefilling 51.6%), while white-box tools (SAE, steering vectors, logit lens, activation oracle) beat the default only on some targets (35.5%). Auditability varied widely by training configuration: SDF+SFT models were easiest to audit (51.3% average) and KTO-trained TD models hardest (22.2%). The report also identifies a tool-to-agent gap: tools that can present evidence do not necessarily improve agent performance, due to underutilization of tools, noise, and difficulty generating hypotheses.

## Practical use

For alignment auditing researchers, it offers a reproducible tool-comparison benchmark with conclusions: auditing tools should be evaluated on target models across multiple training configurations, and scaffolded input generation matters more than any single affordance. Models, training data, agent scaffolds, and the evaluation framework are released, enabling quantitative iterative development of auditing tools.

## Evidence and limitations

Target models are narrowly explicit fine-tunes and may be easier to audit than models with diffusely emergent behaviors; the main results use a single base model (Llama 3.3 70B), and pre-existing quirks of the base model were not cleaned up. Behaviors were judged automatically by LLM classifiers, so success-rate estimates depend on classifier reliability; the report itself notes that further scaffold optimization could improve agent performance.

[Source](https://arxiv.org/pdf/2602.22755)
