---
article_id: e5838d162a66e8a61243
source_content_hash: 2be21d02eb0c111b379480b47c39c4fcac41b5da05c408501184e11684072c78
source_summary_hash: 42534d8dae13be2c5e07fa71b6db0ffc0c5ed450891358928da8c5af1a57b3ed
generated_at: '2026-12-11T03:02:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We then fine-tune a language model with reinforcement learning (RL)
  to produce summaries that score highly
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:03:29+00:00'
  input_hash: 98881fb97f7a52987705bcecb2506dfd76d416cff4f14ba9fe25f1a485a3c139
---

# Learning to Summarize with Human Feedback: Training a Text Summarization Model with RLHF

OpenAI's blog describes training an English summarization model with RLHF: first supervised fine-tuning of GPT-style models (mainly 1.3B and 6.7B parameters) on the Reddit TL;DR dataset, then training a reward model on about 65,000 human preference comparisons, and finally PPO-based reinforcement learning fine-tuning with a KL penalty. The 1.3B human-feedback model beat a 12B supervised-only model, and summaries from the 1.3B and 6.7B models were preferred over the original post TL;DRs by annotators; the approach transferred to CNN/DailyMail news without further fine-tuning, where the 6.7B model scored above human reference summaries when summary length was controlled.

## Practical use

Useful for learning the concrete four-step RLHF training pipeline, data quality controls (roughly 80 contracted labelers with onboarding and consistency monitoring), and experimental evidence that reward model overoptimization degrades summary quality, relevant to research on human-feedback training and reward model proxy problems.

## Evidence and limitations

Evaluations relied on OpenAI-hired labeler preferences and 1-7 human ratings rather than independent benchmarks; with length controlled, the 6.7B preference rate dropped from 70% to 65%, indicating some gains came from longer summaries. Models achieved full overall scores in only 45% of 7-point evaluations and can produce inaccurate summaries; training data came from lightly moderated Reddit posts and may yield biased or offensive content. RL fine-tuning of the 6.7B model took about 320 GPU-days, and the blog reflects experiments at the time, not current product capabilities.

[Source](https://openai.com/index/learning-to-summarize-with-human-feedback)
