---
article_id: 97222a7cf729db25b226
source_content_hash: 332e2b214b9fb2a6952eff3afeeab80e2b5abcc06f023e8fb19578c9ad4451a7
source_summary_hash: 74dddcfd0b7b75e4893124f88406d337753db84da863756a1894555894126e6e
generated_at: '2026-11-13T10:50:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We find that the RLHF models are increasingly difficult to red team
  as they scale
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: 7c37f1da6f76c97c02bda9d39400e531eb42bb2ed69a0c37f36fa32485d812d0
---

# Red teaming language models to reduce harms: methods, scaling behaviors, and lessons learned

The study compares red-teaming performance across four types of language models at 2.7B, 13B, and 52B parameters: plain models, prompt-guided models, rejection-sampling models, and RLHF models. RLHF models become harder to successfully attack as they scale, a trend the other types do not show; the study releases data from 38,961 red-team attacks and describes the testing process, statistics, and uncertainty, covering offensive language as well as more subtle nonviolent unethical outputs.

## Practical use

Provides data and methodology for designing red-teaming efforts, analyzing scaling effects of different safety training methods, and building comparable testing protocols.

## Evidence and limitations

Conclusions are limited to the models, attack process, and harm definitions used in the study; being harder for red teams to break does not mean the models have no harmful behavior, and the summary does not give complete success rates per attack type.

[Source](https://www.anthropic.com/research/red-teaming-language-models-to-reduce-harms-methods-scaling-behaviors-and-lessons-learned)
