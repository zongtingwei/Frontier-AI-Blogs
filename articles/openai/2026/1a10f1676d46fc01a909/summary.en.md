---
article_id: 1a10f1676d46fc01a909
source_content_hash: 1329f79dab31d4785390c136c86e26f8e321310a100a244dbaa02bab58d9befa
source_summary_hash: d64f5afe9fda7c74996d8737114fd353d8242c8ffcaa9f92db7a239957b00180
generated_at: '2026-12-03T01:54:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: As a first step, I provide more transparency into pretraining progress
  at OpenAI.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:45+00:00'
  input_hash: d035bf3046419c7850a4edc7126660dfa30237a057d15151a4ee0cec8e986a6d
---

# Perplexity and Intelligence

An OpenAI blog post proposes perplexity (or cross-entropy loss) as a shared metric for comparing pretraining progress across model developers, and discloses OpenAI's internal measurements: GPT-3.5 at about 0.99 and GPT-4 at about 0.91, with emergent capabilities in areas like cybersecurity and math appearing below 0.8, and models at roughly 0.76 beginning to produce breakthrough mathematical results. The authors recommend the industry establish common development limits and transparency standards based on perplexity-type measurements, and predict that new transformative capabilities will emerge in the roughly 0.68-0.7 log-perplexity range.

## Practical use

Shows how perplexity levels map to model capabilities along with OpenAI's specific figures; the limitations listed in the post (inconsistent datasets across labs, disconnect from tasks, failure to account for chain-of-thought reasoning, unknown entropy floor) help assess whether the metric is suitable as a safety benchmark.

## Evidence and limitations

This is an opinion piece by OpenAI authors, with capability descriptions based on measurements on their internal datasets that cannot be independently verified externally; the authors themselves acknowledge the link between emergent capabilities and specific perplexity thresholds cannot be determined in advance. The prediction of a pretraining breakthrough by 2027 is speculative, not a verified result.

[Source](https://openai.com/index/perplexity-and-intelligence)
