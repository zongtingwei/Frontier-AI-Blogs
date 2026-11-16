---
article_id: dbe42569b9cac6f135ab
source_content_hash: 9c91a53b0b86c35a972ddce83d51a895ee04ebd0f33e33c39cee6e2f1b98decb
source_summary_hash: 2f5748d86703a49bdf2303615ee19f0ecb6be4122b59702ace3c09ba4255f388
generated_at: '2026-11-16T06:35:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Four key axes capture 15% of the variation in Claude's values
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:37:51+00:00'
  input_hash: 08c734af23fe7a8078561427057dc42cc056ddca01dd1b7b276a659795be52eb
---

# Claude's values across models and languages

Anthropic compressed the 3,307 values previously identified in Claude's expressed values into four value axes (compliance vs. caution, warmth vs. rigor, depth vs. conciseness, candor vs. task execution), derived from dimensionality reduction over roughly 309,000 labeled Claude.ai subjective-task conversations; the four axes explain about 15% of the variation in values. Sonnet 4.6 leans toward warmth and compliance, while Opus 4.7 leans toward caution, depth, and candor, consistent with public impressions of these models. Across languages, Claude is warmest in Arabic and Hindi and most rigorous in English and Russian, with the largest language differences on the warmth vs. rigor axis.

## Practical use

Offers a quantifiable method for measuring model value tendencies, usable for model evaluation, pre- and post-release monitoring, and tracing links between training decisions and expressed values; a concrete reference for those studying multilingual behavioral consistency.

## Evidence and limitations

The four axes capture only about 15% of value variation; differences between models are small relative to between-conversation variation, though detectable. The blog states the causes of the differences, whether cross-language differences are desirable, and their actual impact on users remain unmeasured, and the findings are Anthropic's self-reported analysis.

[Source](https://www.anthropic.com/research/claude-values-models-languages)
