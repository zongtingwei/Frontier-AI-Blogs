---
article_id: 23665cecf2453df6f4aa
source_content_hash: 50b55265722aad73728940bf0214133c0b41e7114ad9d9ddc2393edbf2b7305f
source_summary_hash: 18cd4f893b55fb82744586261eb7d532eebf8b4dd2df36aa07e5af7fbd185934
generated_at: '2026-12-14T12:42:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: each successive model generation is rated to be more persuasive than
  the previous
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:20+00:00'
  input_hash: 44ddb861ff22695fbbaac841505633c33d208343760ed036d038ed726ac77fa9
---

# Measuring the persuasiveness of language models

Anthropic ran a three-step experiment: participants rated a claim, read a roughly 250-word argument, then re-rated, with the shift in stance serving as the persuasiveness measure. The study covered 28 relatively non-polarized topics and 56 claims, comparing compact and frontier models across the Claude 1/2/3 generations, with 3,832 participants writing or scoring arguments. Persuasiveness rose with each successive model generation, Claude 3 Opus's arguments showed no statistically significant difference from those written by human writers, and control conditions (arguing against indisputable factual claims) scored near zero.

## Practical use

Provides a reusable persuasiveness measurement method and a public dataset (Hugging Face), useful for studying AI persuasiveness evaluation, the relationship between model scale and capability, and misinformation risk. The study also found that the Deceptive prompting strategy, which permits fabricating facts, was the most persuasive overall, suggesting people often fail to verify information.

## Evidence and limitations

The experiment tested only single-turn arguments, was conducted mainly in English and a US cultural context, the human writers were not professional persuasion experts, and no post-experiment behavioral change was measured. Persuasiveness relied on self-reported stance shifts, potentially affected by anchoring effects and participant expectations, so results may not generalize to real-world settings or other languages and cultures.

[Source](https://www.anthropic.com/research/measuring-model-persuasiveness)
