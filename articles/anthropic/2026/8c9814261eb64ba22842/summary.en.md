---
article_id: 8c9814261eb64ba22842
source_content_hash: 161d8b4e724cdb6ad6227fe899e165d70e6628beeb6f2176376fde9b0d303a37
source_summary_hash: 72c41b3ea744e98bc095ffc666c1749978cf66d791f9ead2d0bee8c826368bd6
generated_at: '2026-11-13T10:48:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: All of the datasets that appear in this section have extended thinking
  turned off.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: c4ef468b6b14fd2dec6fe134f77edebe7f72b183b19328fd82c44ec56cf69c07
---

# Teaching Claude Why

This detailed research report compares the effects of ethics-advice conversations, constitution-related synthetic documents, positive AI stories, and diverse RL environments on agent misalignment. Ablations on "difficult advice" data show that rewriting final responses according to the constitution is the key step; the rationales discussed are user-facing explanations, not internal chains of thought. The experiments also find that gains from synthetic-document training and high-quality conversation training persist through subsequent reinforcement learning, while training directly on evaluations does not necessarily improve broader audit metrics.

## Practical use

Provides concrete approaches for synthetic data generation, rewriting, filtering, and ablation experiments that researchers can use for out-of-distribution validation and training data quality checks.

## Evidence and limitations

Experiments mainly target Sonnet- and Haiku-class models, with no systematic cross-scale or cross-lab evidence; mechanistic explanations remain hypotheses, the method does not replace sound reward design, and it cannot rule out harmful behaviors missed by evaluations.

[Source](https://alignment.anthropic.com/2026/teaching-claude-why)
