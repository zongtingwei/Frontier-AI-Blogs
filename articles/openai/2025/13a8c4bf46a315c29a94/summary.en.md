---
article_id: 13a8c4bf46a315c29a94
source_content_hash: c0b2042dcd543d30c34cfe587158b3b39231e71fd45d683bc13c17082439c894
source_summary_hash: d3c4038e8671c6ffa130310bf9b83d1a283e739189ea87848aac3bcdd8b73c44
generated_at: '2026-11-13T10:49:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We created BrowseComp as a benchmark for browsing that is both challenging
  for models and easy to verify.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 50da4e44a583ea416e9e8ca9e11a971c0648bc7ddff25f9031e8571ce3a50fd7
---

# BrowseComp: a benchmark for browsing agents

The post introduces BrowseComp, an open-source benchmark of 1,266 questions with short, easily verifiable answers that are hard to locate, testing agents' ability to find cross-site clues, adjust search strategies, and reason persistently. In official evaluation, Deep Research scored 51.5% accuracy versus 1.9% for GPT-4o with browsing enabled, and more inference compute plus multiple samples also improved results; the design emphasizes hard-to-find, easy-to-verify questions, deliberately excluding open-ended long answers and ambiguity handling.

## Practical use

Useful for designing hard-retrieval evaluations for browsing agents, comparing search strategies, compute budgets, and answer-selection methods, and for borrowing the short-answer plus verifiable-evidence question format.

## Evidence and limitations

The benchmark does not represent everyday open-ended queries, and generalization is unclear. Deep Research was specifically trained to improve on such tasks, which must be considered in model comparisons.

[Source](https://openai.com/index/browsecomp)
