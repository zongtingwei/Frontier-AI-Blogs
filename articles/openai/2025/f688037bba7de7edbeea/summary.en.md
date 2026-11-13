---
article_id: f688037bba7de7edbeea
source_content_hash: 2109063878516250ddc5fb9e654cc892be2153cd5c773dff3bf3134f329a19e9
source_summary_hash: 28c8280c4dff70129bbf82412abc1045e9d0e4272b134d8a1714666d28ab64c5
generated_at: '2026-11-13T10:49:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It spans 2,278 questions across 12 languages and 10 cultural domains
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:08+00:00'
  input_hash: c94cbfe85334817f5518cccd2680dd629072b0ac49259c58c5dab9ffa5e80dc4
---

# Introducing IndQA

IndQA is a benchmark built with 261 Indian domain experts, spanning 2,278 questions across 12 languages and 10 cultural domains, testing knowledge and reasoning in cultural context. Each question has an English translation, expert scoring rubric, and ideal answer, judged by a model grader against weighted criteria; questions were adversarially filtered against then-current OpenAI models to preserve difficulty and track model improvement over time.

## Practical use

Offers a reference for culturally sensitive, multilingual open-ended QA evaluation in question design, expert review, and fine-grained scoring, and for observing progress within a model family.

## Evidence and limitations

Questions differ across languages, so scores do not directly form a language-capability leaderboard; adversarial filtering against OpenAI models may affect cross-vendor comparisons, and the text provides no specific model scores.

[Source](https://openai.com/index/introducing-indqa)
