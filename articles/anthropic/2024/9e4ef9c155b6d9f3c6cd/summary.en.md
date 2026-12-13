---
article_id: 9e4ef9c155b6d9f3c6cd
source_content_hash: dd2bcf5cdf3922cea8d1fdf9d8469e24a7b4393aacd4a0cecec5d4bcece07174
source_summary_hash: 42f83f438fa052959f4c7df6d4cc07a115bfbe8c25ddf9339810e4540773e07d
generated_at: '2026-12-13T12:42:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: by looking at a screen, moving a cursor, clicking buttons, and typing
  text
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:05+00:00'
  input_hash: 2b9b6132023c1afcc49bdee3c6e339b0d81861d0b058d544735fe12fa172d3e7
---

# Introducing computer use, a new Claude 3.5 Sonnet, and Claude 3.5 Haiku

Anthropic released an upgraded Claude 3.5 Sonnet with improved coding and tool-use performance at unchanged price and speed: SWE-bench Verified rose from 33.4% to 49.0%, TAU-bench retail from 62.6% to 69.2%, and airline from 36.0% to 46.0%. It also launched Claude 3.5 Haiku, which outperforms the previous largest model Claude 3 Opus on multiple benchmarks with a 40.6% SWE-bench Verified score, and opened a public beta of computer use, letting Claude operate a computer by looking at a screen, moving a cursor, clicking, and typing; it scored 14.9% on OSWorld's screenshot-only category versus 7.8% for the next-best system.

## Practical use

Readers can compare benchmark results across the Claude 3.5 series, learn how to access the computer use API and its intended uses (automating repetitive processes, building and testing software, open-ended research tasks), and see early use cases from companies like Asana and Replit.

## Evidence and limitations

Benchmark scores are company-reported, and computer use was in public beta with acknowledged error-proneness: it struggled with scrolling, dragging, zooming, and other actions, and scored only 22.0% on OSWorld with a multi-step cap. Anthropic recommended using it only for low-risk tasks.

[Source](https://www.anthropic.com/news/3-5-models-and-computer-use)
