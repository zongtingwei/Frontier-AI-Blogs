---
article_id: f688037bba7de7edbeea
source_content_hash: d7308fd0c458841b640650d1b10c054c2c5235befb69b93c13a094f7644bdc35
source_summary_hash: e2ed893a623c491f080ec9f427313060fa7f4aaba916cd6552f18807b3010026
generated_at: '2026-12-19T06:37:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: IndQA is not a language leaderboard; cross-language scores shouldn't
  be interpreted as direct comparisons
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:44+00:00'
  input_hash: 643c2b0a27b749028fd20e8b529268d3c2bb00c52d0073edef13b58f443cf5e2
---

# Introducing IndQA

The blog introduces IndQA, a benchmark of 2,278 questions covering 12 languages and 10 cultural domains, written by 261 Indian domain experts on topics including architecture, food, history, and religion. Each question includes a native-language prompt, an English translation, a scoring rubric, and an ideal answer, with rubric-based scoring weighted by expert-set criteria. Questions were adversarially filtered so that only those that models including GPT-4o, OpenAI o3, GPT-4.5, and some GPT-5 variants could not pass at the time were kept.

## Practical use

Readers can learn how the benchmark and its scoring mechanism were built, and how rubric-style culturally grounded questions can evaluate models' cultural and reasoning abilities in non-English languages; the research community can use the methodology to create similar benchmarks for under-covered languages or domains.

## Evidence and limitations

The questions are not identical across languages, and IndQA is not a language leaderboard; cross-language scores should not be read as direct comparisons of language ability, and OpenAI states the benchmark is only intended to measure progress within the same model family. Adversarial filtering against OpenAI models may disadvantage fair comparison between OpenAI and external models, and evaluation conclusions at release do not reflect later model performance.

[Source](https://openai.com/index/introducing-indqa)
