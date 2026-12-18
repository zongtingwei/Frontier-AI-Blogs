---
article_id: e5838d162a66e8a61243
source_content_hash: 0ce776513c241c5d5a72435b272637cc7711f37944c148443eb4d94b1471c41e
source_summary_hash: 5db6515d95ac305deeb0e486bd0b46c1b2a1b5c989f636738490b1ba4e8f66c0
generated_at: '2026-12-18T02:48:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: outperforms our 12B model trained only with supervised learning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:53+00:00'
  input_hash: 2a437e7d7331d083e1882b44531f8513ae6c994074261172a9abd2041cc18824
---

# Learning to Summarize with Human Feedback

The blog describes OpenAI's use of reinforcement learning from human feedback (RLHF) to train summarization models: they first collected about 65K pairwise summary comparisons to train a reward model, then fine-tuned a GPT-3-style model with PPO (with KL penalty, one million episodes total). The resulting 1.3B-parameter model outperformed a 12B model trained only with supervised learning, and a model trained on Reddit TL;DR transferred to CNN/DailyMail news summarization without further fine-tuning. For data quality, the authors report hiring roughly 80 hourly-paid contractor labelers, with training, interface design, and consistency monitoring used to maintain labeling quality.

## Practical use

Serves as a concrete reference for the RLHF training pipeline, including reward model training, PPO optimization, tuning the KL coefficient to curb overfitting, and label quality control; the transfer experiments show the learned skill is not confined to the training domain.

## Evidence and limitations

Results rest on human preference evaluations rather than objective metrics; after controlling for summary length, the 6.7B model's preference rate fell from 70% to 65%, indicating some gains came from length bias. The authors report the model still produces inaccurate summaries, achieving a perfect overall score only 45% of the time (below human level); the data comes from lightly moderated Reddit posts and may yield biased or offensive summaries; fine-tuning the 6.7B model took about 320 GPU-days, and the blog reflects the research state at the time.

[Source](https://openai.com/index/learning-to-summarize-with-human-feedback)
