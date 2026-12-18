---
article_id: 7f82d995c515e5ba429e
source_content_hash: 11c457c25bb2d04f7c692ea45fe4da30c7a21ce4208867d19036e71e56354da4
source_summary_hash: bf11282a013bb3dd1a3b980f6859a55bf309b62230c5de0a8221b4047e57159b
generated_at: '2026-12-18T01:58:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Fyxer pairs OpenAI models with 500,000+ hours of EA workflows and real
  user feedback
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:48+00:00'
  input_hash: dcefefedbed7e231ef11de00a5cea040477852393b0c9b43cd8a7c288b6c84a2
---

# How Fyxer Built an AI Executive Assistant People Trust

Fyxer combines OpenAI models with over 500,000 hours of labeled executive assistant workflows, splitting email handling into 30–50 specialized models for reply classification, intent analysis, memory retrieval, and draft generation. The system forms a self-training loop through supervised fine-tuning, LoRA, and Direct Preference Optimization (DPO) based on user edits, with each change rolled out only after reaching statistical significance in A/B tests. The blog reports 53% of AI drafts are accepted unchanged, ARR grew from $1 million to $32 million in 2025, and 90-day retention exceeds 90%.

## Practical use

Offers builders of high-context AI products three concrete methods: splitting a single text generation task into multiple narrow specialized models, fine-tuning on real job workflow data, and converting user edit behavior into DPO training data validated with A/B testing.

## Evidence and limitations

The reported figures (53% draft acceptance, retention, ARR) are Fyxer's own self-reported numbers, not third-party evaluations; the approach is limited to an email assistant product and its applicability to other domains is unverified; the future plans section is company vision rather than results.

[Source](https://openai.com/index/fyxer)
