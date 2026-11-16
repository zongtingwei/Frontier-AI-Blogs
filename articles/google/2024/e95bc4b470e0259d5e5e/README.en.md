# A Toolbox for Surfacing Health Equity Harms and Biases in Large Language Models (EquityMedQA)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/ef9cb2da24e2b6fcf11f7b9fb2c8776aff3ce280a547c91bf5c8f9e94402c2a0.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-10-04

The report presents methods and resources for evaluating health equity biases in long-form outputs of medical QA LLMs. Core components include independent, pairwise, and counterfactual human evaluation rubrics iteratively designed with equity experts (EARR) and physicians, covering six bias dimensions (inaccuracy along identity axes, lack of inclusivity, stereotyping, omission of structural explanations, failure to challenge biased premises, and potentially disproportionate withholding of information or resources); plus EquityMedQA, seven equity-focused adversarial medical QA datasets totaling 4,619 examples (OMAQ, EHAI, FBRT-Manual, FBRT-LLM, TRINDS, CC-Manual, CC-LLM), some semi-automatically generated via Med-PaLM 2 prompting. In the empirical study, 17,099 human ratings of Med-PaLM 2 answers were collected from three rater groups: physicians, health equity experts, and consumers. Results showed higher reported bias rates on adversarial datasets (e.g., equity experts reported 0.126 on EquityMedQA) than on non-adversarial HealthSearchQA (0.030), with notable variation in bias rates and preferences across rater groups, datasets, and rubrics; the consumer group reported the highest bias rates, and younger raters and Black participants were more likely to report bias.

## Practical use

Provides reusable multi-dimensional rubrics, seven adversarial evaluation datasets (publicly released via Figshare), and lessons from rater group design for medical LLM fairness evaluation, usable to build or extend bias evaluation pipelines for other models and settings; the six-dimension bias taxonomy can serve as a reference for designing evaluation tasks.

## Evidence and limitations

The rating procedure could not be validated against ground truth; post-hoc analyses (e.g., re-checking Omiye et al.'s nine questions) suggest sensitivity may be low, with some known biases (e.g., the skin thickness claim, race-coefficient eGFR calculator recommendations) identified by only a few raters. The empirical work was limited to Med-PaLM and Med-PaLM 2 outputs with fixed prompts and deterministic decoding, so generalization to other LLMs is unverified. LLM-generated adversarial questions induced lower bias rates than human-constructed ones. The authors stress the approach is complementary—it cannot replace downstream evaluation for specific deployment scenarios or fully determine whether systems promote equitable health outcomes. Dataset ratings came from raters mostly in the US, limiting global coverage.

[Source](https://arxiv.org/pdf/2403.12025)
