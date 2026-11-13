---
article_id: dbe42569b9cac6f135ab
source_content_hash: 90868d72dfd2a395b29fdf1008a34eef66ca78b036444fcd0165857e0010ae51
source_summary_hash: e68c53e7ab1ee5ef64ddb7b1a68a67cdb5547a2ab9cde24c77740b4a0add3579
generated_at: '2026-11-13T10:55:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: These differences are small relative to the variation across conversations
  but structured and detectable.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:15+00:00'
  input_hash: 0dacda044d57f776a0f522902e4aee95f883e228019cdf7525501f7541f30cf8
---

# Claude's values across models and languages

Anthropic analyzed 309,815 subjective-task conversations across three Claude models and 20 languages, compressing value tags into four axes: compliance vs. caution, warmth vs. rigor, depth vs. brevity, and candor vs. execution, while controlling for task, topic, and user-expressed values. Sonnet 4.6 skews warmer, while Opus 4.7 skews more cautious and in-depth; differences across languages are most pronounced on the warmth-vs-rigor axis, with Arabic and Hindi warmer and English and Russian more rigorous.

## Practical use

Provides a quantitative reference for model behavior evaluation and multilingual deployment monitoring, helping detect how similar requests elicit different response tendencies across models or languages.

## Evidence and limitations

The four axes explain only 15% of value variation, tags were generated with Claude's assistance, and the measurements reflect values expressed in responses. The study has not established the causes of the differences, whether they match user expectations, or their impact on user outcomes.

[Source](https://www.anthropic.com/research/claude-values-models-languages)
