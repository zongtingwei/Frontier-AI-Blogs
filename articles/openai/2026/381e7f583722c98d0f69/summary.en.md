---
article_id: 381e7f583722c98d0f69
source_content_hash: 4affbcf8a5488d378ddc5d02bb1e7b6418d39c252326e871511ce22187faf7f6
source_summary_hash: db562ed7923dd69b59952e7f19f0468c462f6d09ac5c1f0a7f0647f4fb195d9e
generated_at: '2026-11-13T10:56:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: LifeSciBench includes 750 expert-authored tasks spanning seven workflows
  and seven biological domains.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:15+00:00'
  input_hash: 7cc46c0a03458711c22ea7db2e2ac5655aabb29007b9a425c0cf38433acead06
---

# Introducing LifeSciBench

LifeSciBench is an expert-authored and expert-reviewed benchmark of 750 tasks covering seven workflow categories and seven biological domains, using fine-grained scoring rubrics to assess evidence handling, experimental design, scientific reasoning, and communication. OpenAI reports that GPT-Rosalind achieved a 36.1% overall task pass rate, above GPT-5.5's 25.7%, but GPT-Rosalind remains notably weak on attachment parsing and on numeric and sequence output. Pass rates use a 70% task-level threshold and are reported separately from average rubric scores.

## Practical use

Offers research teams a reference for selecting evaluation tasks and pinpointing model weaknesses, especially for checking evidence grounding, uncertainty handling, and exact-output requirements rather than fluent-sounding answers.

## Evidence and limitations

The benchmark consists mainly of self-contained industry tasks, so it cannot directly measure discovery acceleration, R&D returns, or clinical outcomes. The scientific communication category has only 9 questions, so its results should be interpreted cautiously.

[Source](https://openai.com/index/introducing-life-sci-bench)
