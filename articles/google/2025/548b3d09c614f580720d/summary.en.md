---
article_id: 548b3d09c614f580720d
source_content_hash: eb039b554f3d4127edbae8cbc68c9ea88336ee8ac4b5204fcaa8b5f33bc9f146
source_summary_hash: 71703943252dc1483cc2823786cc2bfa9efb3106de39aea01e71591968ae6777
generated_at: '2026-11-16T11:07:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: produce a total of 3,513 examples, which we are making publicly available
  today
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:22+00:00'
  input_hash: 7ad63a952087fbc8a490f545c66fcecb0d15d8813c96b7daa37ca98ae24ce2c8
---

# FACTS Benchmark Suite: Systematically Evaluating LLM Factuality

The blog introduces the FACTS Benchmark Suite, released by Google with Kaggle, extending the original FACTS Grounding benchmark with three additional factuality benchmarks: Parametric (factoid questions without tools), Search (retrieval and synthesis using a shared web search tool), and Multimodal (factually answering image-based prompts), plus an updated Grounding v2. The benchmarks comprise 3,513 public examples with additional private held-out sets, and the FACTS Score is the average accuracy across the four benchmarks on both sets, managed by Kaggle on a public leaderboard. Gemini 3 Pro leads overall at 68.8%, and all evaluated models scored below 70%.

## Practical use

Useful for comparing leading LLMs across parametric knowledge, search-augmented, multimodal, and grounding factuality tasks; public sets are available on Kaggle for reproduction and follow-up research.

## Evidence and limitations

The benchmarks focus on Wikipedia-answerable factoid and short-form questions, and leaderboard results reflect the release time; private sets are managed by Kaggle, with methodology details in the official tech report.

[Source](https://deepmind.google/blog/facts-benchmark-suite-systematically-evaluating-the-factuality-of-large-language-models)
