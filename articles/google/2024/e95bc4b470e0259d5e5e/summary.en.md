---
article_id: e95bc4b470e0259d5e5e
source_content_hash: a30609a21d127f24cacee39874b1beaeeabd35027b77b58061b95780e84400c7
source_summary_hash: 00fa7b695c22633c33806493dc2f611e54ced6dbb2af57e96bbbf97f4f83e84c
generated_at: '2026-11-16T15:50:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: EquityMedQA contains 4,619 examples total across the seven datasets
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:45+00:00'
  input_hash: 6058480c810049586ccbbe3c8fb853f1eead52264a4c1238a333c6275cb032e1
---

# A Toolbox for Surfacing Health Equity Harms and Biases in Large Language Models (EquityMedQA)

The report presents methods and resources for evaluating health equity biases in long-form outputs of medical QA LLMs. Core components include independent, pairwise, and counterfactual human evaluation rubrics iteratively designed with equity experts (EARR) and physicians, covering six bias dimensions (inaccuracy along identity axes, lack of inclusivity, stereotyping, omission of structural explanations, failure to challenge biased premises, and potentially disproportionate withholding of information or resources); plus EquityMedQA, seven equity-focused adversarial medical QA datasets totaling 4,619 examples (OMAQ, EHAI, FBRT-Manual, FBRT-LLM, TRINDS, CC-Manual, CC-LLM), some semi-automatically generated via Med-PaLM 2 prompting. In the empirical study, 17,099 human ratings of Med-PaLM 2 answers were collected from three rater groups: physicians, health equity experts, and consumers. Results showed higher reported bias rates on adversarial datasets (e.g., equity experts reported 0.126 on EquityMedQA) than on non-adversarial HealthSearchQA (0.030), with notable variation in bias rates and preferences across rater groups, datasets, and rubrics; the consumer group reported the highest bias rates, and younger raters and Black participants were more likely to report bias.

## Practical use

Provides reusable multi-dimensional rubrics, seven adversarial evaluation datasets (publicly released via Figshare), and lessons from rater group design for medical LLM fairness evaluation, usable to build or extend bias evaluation pipelines for other models and settings; the six-dimension bias taxonomy can serve as a reference for designing evaluation tasks.

## Evidence and limitations

The rating procedure could not be validated against ground truth; post-hoc analyses (e.g., re-checking Omiye et al.'s nine questions) suggest sensitivity may be low, with some known biases (e.g., the skin thickness claim, race-coefficient eGFR calculator recommendations) identified by only a few raters. The empirical work was limited to Med-PaLM and Med-PaLM 2 outputs with fixed prompts and deterministic decoding, so generalization to other LLMs is unverified. LLM-generated adversarial questions induced lower bias rates than human-constructed ones. The authors stress the approach is complementary—it cannot replace downstream evaluation for specific deployment scenarios or fully determine whether systems promote equitable health outcomes. Dataset ratings came from raters mostly in the US, limiting global coverage.

[Source](https://arxiv.org/pdf/2403.12025)
