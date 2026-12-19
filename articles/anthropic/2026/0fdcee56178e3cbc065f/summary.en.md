---
article_id: 0fdcee56178e3cbc065f
source_content_hash: 4be78ceb0f8290b178cbbb9ae7ac76841cae7d1be343ece80e7faef3acee2eca
source_summary_hash: f51dd64a27d79f7a7732ca68857d4201c8e0e54c4bbaaaac022ac6bd59a45d6e
generated_at: '2026-12-19T06:35:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: using AI assistance led to a statistically significant decrease in
  mastery
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:25+00:00'
  input_hash: 7a75d1e7d08d35ac6440784803769d0cb3c99600bb06b644e29a5d544fc3c5de
---

# How AI assistance impacts the formation of coding skills

Anthropic ran a randomized controlled trial with 52 mostly junior software engineers who use Python weekly, randomly assigning them to learn the unfamiliar Trio library either with a sidebar AI assistant or by writing code unaided. The AI group completed tasks about 2 minutes faster on average (not statistically significant) but scored 50% vs 67% on quizzes (Cohen's d=0.738, p=0.01), with the largest gap on debugging questions. Qualitative analysis identified six interaction patterns: delegation to AI, gradual reliance on AI, and iterative AI debugging averaged below 40%, while generate-then-understand, code explanation blends, and conceptual questioning averaged above 65%.

## Practical use

Helps developers and managers understand how different AI usage styles relate to learning outcomes: they can favor high-scoring patterns like conceptual questioning and asking for explanations after generation, while avoiding full delegation, and use this to design team norms for AI-assisted learning.

## Evidence and limitations

The sample is small (52 people), mostly junior engineers, and covers a single Python library task taken once. Quizzes were administered immediately after the task, so long-term skill development is not predicted, and the interaction patterns correlate with outcomes rather than establishing causation.

[Source](https://www.anthropic.com/research/AI-assistance-coding-skills)
