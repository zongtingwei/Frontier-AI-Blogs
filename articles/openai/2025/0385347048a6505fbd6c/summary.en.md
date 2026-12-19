---
article_id: 0385347048a6505fbd6c
source_content_hash: 9b126ab38f6324e96ef01398361fa6fdde26a955d59dfd8d998f0e13518bfd7d
source_summary_hash: 4ab644456879c208bca0b4939a3acf197c5daf7aa15ba57ce435c742f6d5b218
generated_at: '2026-12-19T06:35:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Preliminary results show significant improvements in model adherence
  to the Model Spec compared to our best system last May
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:02+00:00'
  input_hash: f2c595f6bb22a0ca25c20f74f3ab60f1beda73b76d5a06e9d84d0b0ec5364d46
---

# Sharing the latest Model Spec

OpenAI released a major update to its Model Spec, defining how its models should behave. Revised based on external feedback and alignment research, it clarifies a chain of command (platform, developer, user priority), principles around seeking truth, doing good work, maintaining boundaries, and an approachable style, and emphasizes intellectual freedom: sensitive topics may be discussed, but the model won't assist behavior causing real-world harm. Company-reported preliminary results show notably better adherence to the principles than its best system last May; evaluation prompts are open-sourced and the spec itself is contributed to the public domain under a CC0 license.

## Practical use

Developers and researchers can freely access and adapt the Model Spec and evaluation prompts from GitHub for designing behavior specs and alignment evaluations for their own systems; principles like chain of command show how platform-level rules are balanced against developer and user customization.

## Evidence and limitations

The company-reported adherence gains may partly stem from policy changes rather than purely improved alignment; a pilot study of about 1,000 participants doesn't cover broad perspectives; OpenAI notes significant room for improvement and plans to keep expanding the challenge set.

[Source](https://openai.com/index/sharing-the-latest-model-spec)
