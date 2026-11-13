---
article_id: 687d02cff737b9059cad
source_content_hash: d35e31742be3d6bc320431220edd4c52cdc7bb1e0ebe9f51a37538e7efb9765a
source_summary_hash: ed79a346eeec3118f862fb14c8652f72283ba852c9b25f86370c42bda269ac09
generated_at: '2026-11-13T10:49:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: SafetyKit benchmarks each new OpenAI model against its hardest cases,
  often deploying top performers the same day.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:45+00:00'
  input_hash: 0b1149ebcebb43f1200b76fdb68eac88e36342604650d4cee7b92d646cf8671b
---

# SafetyKit scales risk agents with OpenAI's most capable models

The article describes how SafetyKit organizes multimodal agents by risk category, combining GPT-5, GPT-4.1, reinforcement fine-tuning, deep research, and CUA to handle fraud detection, merchant verification, and policy disclosure checks. The company self-reports reviewing all customer content, over 95% accuracy in internal evaluations, daily volume growing from 200 million to over 16 billion tokens in six months, and GPT-5 improving benchmark scores by over 10 points on its hardest visual tasks.

## Practical use

Offers a case study of combining policy libraries, structured outputs, and task-specific models into a moderation workflow, and shows using hard-case evaluations to decide model upgrades.

## Evidence and limitations

Accuracy, performance gains, and volume are company-reported; no evaluation samples, category distributions, or false positive/negative details are disclosed. Moderation coverage and benchmark gains do not directly prove reduced actual fraud losses or regulatory risk.

[Source](https://openai.com/index/safetykit)
