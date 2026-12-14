---
article_id: dbe42569b9cac6f135ab
source_content_hash: a588e915de5ab7182b6c51e5144c0124b57f841bd7cfd1536d9ccb9d6f9d41cd
source_summary_hash: 2943f9c1b379c7957c76743e21c32eec43710a98b86b5c00992d07bc54288362
generated_at: '2026-12-14T12:41:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We applied this approach to measure how the values Claude expresses
  vary
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:16+00:00'
  input_hash: 3883dc66ccc361efa9c29b492eeb11fcc232bfdae46b60a98829cddd8f3cc210
---

# Claude's values across models and languages

Anthropic compressed 3,307 values identified in prior research into four 'value axes' (Deference vs. Caution, Warmth vs. Rigor, Depth vs. Brevity, Candor vs. Execution), applied via a privacy-preserving analysis tool to 309,815 subjective-task Claude.ai conversations for dimensionality reduction. Results show Opus 4.7 leans toward caution, depth, and rigor, while Sonnet 4.6 leans toward deference and warmth, matching outside subjective impressions of the models' personalities; across 20 languages, Arabic and Hindi lean most toward warmth, while English and Russian lean most toward rigor.

## Practical use

Offers an empirical, quantifiable method for measuring model value tendencies, plus concrete cross-model and cross-language measurements useful for understanding behavioral differences, designing evaluations, and comparing values across models.

## Evidence and limitations

The four axes explain only about 15% of the between-conversation variance in values; results rest on sampled Claude.ai conversations with Claude self-labeling, and although task, topic, and user values were controlled, causality is not established. The blog notes the causes of the differences and which differences are desirable remain unclear, and both official self-assessment and user-perception corroboration are subjective reference points.

[Source](https://www.anthropic.com/research/claude-values-models-languages)
