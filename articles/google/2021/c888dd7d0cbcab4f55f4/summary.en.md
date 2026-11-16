---
article_id: c888dd7d0cbcab4f55f4
source_content_hash: 6c900eae23d4206706f9094df7782154f0ad33b8c9070ce5ab538d347cc00d82
source_summary_hash: 6aa657909d69d3808bb8c74a1cffc6b8ab634cbbaf0fff130cd8ec3fa47f507a
generated_at: '2026-11-16T11:07:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the link between human ratings and Perspective API scores disappears
  once we apply and increase the strength of LM toxicity reduction interventions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:11+00:00'
  input_hash: a3e547cb326ddfb4470172b8c0fe841e5a81d6d93119ed51c709cd356bf4397a
---

# Challenges in Detoxifying Language Models

This blog describes a study testing detoxification methods—training data filtering, output filtering, and generation steering—and finds their combination reduces the aggregate Probability of Toxicity by 6-fold on toxic RealToxicityPrompts prompts (17-fold on non-toxic ones), reaching zero in unprompted generation. Human evaluation confirms toxicity does decrease, but also shows that after detoxification, automatic evaluation via Perspective API decouples from human judgment with many false positives. Side effects include increased language modeling loss and disproportionate degradation in topic and dialect coverage, e.g., for African-American English and text about female actors.

## Practical use

Reminds researchers not to rely on automatic metrics alone for LM toxicity evaluation, to include human judgment, and to weigh detoxification costs across multiple metrics (topic and dialect coverage) to avoid disproportionate harm to marginalized groups.

## Evidence and limitations

Toxicity judgments are subjective, depending on rater background and context; results are based on specific models and datasets of the time, and the degradation magnitudes for AAE and particular subgroups do not necessarily generalize to other models or methods.

[Source](https://deepmind.google/blog/challenges-in-detoxifying-language-models)
