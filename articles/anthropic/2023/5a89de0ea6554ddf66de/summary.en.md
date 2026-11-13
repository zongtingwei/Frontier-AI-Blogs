---
article_id: 5a89de0ea6554ddf66de
source_content_hash: c44a04b84d6428dfc3e0137f82d8053ec21a0e4ad86f93139767c613ae56965f
source_summary_hash: 28d2c3931a2cd24a782ce703336b36262dc4bdab3085f93f657a70fc65d5c6a4
generated_at: '2026-11-13T10:50:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: and systematically vary the demographic information in each prompt.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:19+00:00'
  input_hash: 5b1f781339c5d148102f75645b75a02b7f33068b559a0b336dce2bba113fc0ce
---

# Evaluating and mitigating discrimination in language model decisions

The research proposes a proactive method for assessing discrimination risk in language models: the model generates prompts covering 70 categories of social decision scenarios with systematically varied demographic information, and differences in model decisions are compared. Testing on Claude 2.0 showed bias or unfavorable treatment of certain groups in some scenarios without intervention, while carefully designed prompts significantly reduced these differences; the dataset and prompts are public and cover hypothetical uses not yet deployed.

## Practical use

Offers developers and policy researchers an approach for screening discrimination risk across scenarios, with reference designs for demographic contrast and prompt-intervention evaluation.

## Evidence and limitations

Evidence comes from simulated prompts and a specific model, and does not guarantee fairness in real financing, housing, or similar decisions. The authors explicitly do not support or allow models to be used for the high-stakes automated decisions studied.

[Source](https://www.anthropic.com/research/evaluating-and-mitigating-discrimination-in-language-model-decisions)
