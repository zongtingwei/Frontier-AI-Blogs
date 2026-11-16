---
article_id: 28e34c5c81d12e818fec
source_content_hash: f2ade1448a17ff0f7e75794c80b94ceac07d80def32ade6e4f55671554ca649f
source_summary_hash: 3c6e8ed43552ed129f4206c0beebaa66108f7908c2881641d9115a36ad6f347a
generated_at: '2026-11-16T15:49:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: experts preferred Gemini 2.5 Pro in 73.2% of these match-ups
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:45+00:00'
  input_hash: 150d8f6084334a9f57f8c1ca8087caaf7426173f620ad7da321198e718684fbd
---

# Evaluating Gemini in an Arena for Learning

A technical report from Google's LearnLM team describes a Pedagogy Arena built in May 2025: 189 educators blind-tested role-played 49 learning scenarios in multi-turn conversations with Gemini 2.5 Pro, Claude 3.7 Sonnet, GPT-4o, ChatGPT-4o, and OpenAI o3, while 206 experts independently rated 1,333 match-ups on a 25-item teaching rubric. Excluding ties, experts preferred Gemini 2.5 Pro in 73.2% of match-ups, and it ranked first on all five dimensions: managing cognitive load, inspiring active learning, deepening metacognition, sparking curiosity, and adapting to the learner. In targeted tests it had the smallest grade-level bias (0.99) in text rewriting for lower reading levels, tied ChatGPT-4o at 84.1% accuracy in grading 2,000 Ghanaian student answers against a school rubric, and led Khan Academy's math error-identification benchmark at 87.4%. The report also notes a gap between immediate student preference and pedagogical soundness: educators role-playing students tied Gemini 2.5 Pro and ChatGPT-4o first, whereas independent expert review clearly favored the former.

## Practical use

Demonstrates a multi-turn, two-stage blind evaluation design for AI teaching ability (scenario library, 25-item rubric, Elo ranking) that can be reused for evaluating pedagogical models; the quantitative data allow comparison across models on specific teaching tasks.

## Evidence and limitations

Results come from Google's self-reported evaluation with model snapshots from around May 2025, based on single-conversation snapshots of 49 scenarios with no validation of long-term learning outcomes; expert review is costly and scenario coverage is limited, and the report itself states that pedagogical gains translating into better learning outcomes still require randomized controlled trials.

[Source](https://storage.googleapis.com/deepmind-media/LearnLM/learnLM_may25.pdf)
