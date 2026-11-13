# Diffuse AI Control on Fuzzy Tasks: An Adversarial Evaluation of Diffuse AI Threats

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/8858355cae98467cc49b7842dcc6f725dd2ecea7408d109ce70b3cdee63b4beb.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-04

The report formalizes AI control evaluation for diffuse threats as a zero-sum Stackelberg game: the blue team uses a weaker trusted model, Claude Haiku 4.5, to construct a weak scoring function for training a stronger model, while the red team seeks behaviors with near-optimal weak scores but poor actual task performance. The task involves writing experimental proposals for research questions from NeurIPS 2025 and ICLR 2026 papers (2,340 training and 302 validation papers), using Sonnet 4.6 with the original papers as a ground-truth proxy scorer and Opus 4.6 as the generator; MO-ASHA-based multi-objective evolutionary prompt optimization found attacks that reduced Opus 4.6 proposals’ proxy scores to 34.7, below GPT-OSS-20B’s 39.3, while keeping weak scores near the optimum (best weak score: 88.4; reported range: w* − ε ≈ 3.6), with similar attacks also working against GPT-5.4 and GPT-OSS-120B. The blue team iteratively repaired the scoring prompt using a saddle-point optimization algorithm, producing a robust prompt b* against which the red team found no further successful attacks, a Pareto frontier near the diagonal, and a small capability tax on benign models (maximum proxy scores of roughly 75 versus 80); Appendix J reports broadly similar region shapes under RL fine-tuning and applicability of b* to other generators.

## Practical use

The report illustrates targeted ways to circumvent weak scoring on fuzzy tasks such as automated experimental planning, including formulaic “totalizing science” proposals, and presents a prompt-based blue-team defense algorithm; its iterative red–blue optimization workflow and code can inform similar AI control evaluations.

## Evidence and limitations

The findings are limited to the report’s experimental-proposal task and model combinations, and the ground-truth proxy scores have not been quantitatively validated against human assessments. The blue-team result is an existence proof, leaving open whether robust prompts can be discovered with realistically limited information; the model-organism training experiments are preliminary and do not guarantee protection against genuinely scheming models.

[Source](https://arxiv.org/pdf/2606.08892)
