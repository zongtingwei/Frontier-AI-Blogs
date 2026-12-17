---
article_id: e943411c2e8b32ee0aed
source_content_hash: f4efa30e3bfef29fcabfba17b40df8e4a1c21507c8d45ab2db5f142bcdbe0aa1
source_summary_hash: 38538431e7774349d1d21a8769c9381282f6ed55bd8688b62fe0d33c958e726c
generated_at: '2026-12-17T05:41:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: trained to reason from a provided policy in order to label content
  under that policy
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:33+00:00'
  input_hash: 4ecc917ab85c7d0596a4316899658839db0651731c5569d6691d7187bf4a6179
---

# gpt-oss-safeguard technical report

The blog introduces two open-weight reasoning models, gpt-oss-safeguard-120b and gpt-oss-safeguard-20b, fine-tuned from gpt-oss and released under Apache 2.0, designed to label content according to a user-provided policy. The models are text-only, compatible with the Responses API, and support full chain-of-thought, three reasoning effort levels (low, medium, high), and Structured Outputs. OpenAI recommends using them for policy-based content classification rather than directly facing end users, and reports baseline safety evaluations in chat scenarios against the underlying gpt-oss models plus preliminary multilingual chat performance results.

## Practical use

Readers learn the models' design purpose (policy-based content classification), licensing, available features (full chain-of-thought, adjustable reasoning effort, structured outputs), and the scope and conclusions of the official baseline safety evaluations and preliminary multilingual assessments.

## Evidence and limitations

The safety metrics describe chat-scenario performance for a use case OpenAI explicitly says the models are not intended for, and the multilingual evaluation was run in a chat setting, so it does not directly reflect policy-classification performance. The models were trained without additional biological or cybersecurity data, with OpenAI judging that prior worst-case estimates for gpt-oss carry over; the blog provides no specific benchmark numbers.

[Source](https://openai.com/index/gpt-oss-safeguard-technical-report)
