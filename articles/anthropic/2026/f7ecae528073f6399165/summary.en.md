---
article_id: f7ecae528073f6399165
source_content_hash: b21b20b1163e5f80cd962c84f3ff725a2e9e550e61bab68b2d5f73f0707d3f52
source_summary_hash: 92f9151c948d187888d4593d571078fd85ef15f44cbf9e71fe1b181a46903caf
generated_at: '2026-11-13T10:48:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'The A3 pipeline is composed of three main elements: a data generation
  agent, a finetuning agent'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: e7253d16565efe4f114f80d102492d15809b634e14e6910a65639c57786e5a87
---

# A3: An Automated Alignment Agent for Safety Finetuning

The article introduces A3, an open-source framework that, starting from one example of undesired behavior, adaptively generates risk hypotheses plus harmful and benign queries, then uses LoRA finetuning, data reweighting, and hyperparameter search to reduce safety failures and false refusals. Experiments mainly on Qwen-2.5-7B Instruct targeted sycophancy, political bias, and nested jailbreaks, reporting better results than fixed-mix baselines on targeted evaluations and improvements on some external benchmarks. Supplementary Llama experiments revealed more severe catastrophic-forgetting constraints.

## Practical use

Provides an open-source pipeline for turning safety audit findings into finetuning data and iterative fixes, emphasizing jointly measuring safety failures, false refusals of benign requests, and general capability.

## Evidence and limitations

Results come mainly from limited models and three target risk categories and cannot be extrapolated to comprehensive safety; scoring relies on Claude Sonnet 4, generated out-of-distribution tests are constrained by hypothesis design, and the small-model-beats-large conclusion applies only to the specified evaluations.

[Source](https://alignment.anthropic.com/2026/automated-alignment-agent)
