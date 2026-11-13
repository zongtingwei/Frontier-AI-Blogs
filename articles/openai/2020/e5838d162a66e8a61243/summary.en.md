---
article_id: e5838d162a66e8a61243
source_content_hash: 88135c9b69b26aed0007ccc3a6f76a2079716a26c248722cecbcc7a755ea956d
source_summary_hash: ad7961fd5e07c38cfb081fbded80be240a21ab7fb9378fed3c882ca0a3a6a9ac
generated_at: '2026-11-13T10:50:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Eventually optimizing the reward model actually makes things worse.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 73dec6ed0ad0f816cbf3e13323a78504e4236638ed67124d88e0abfed958d65c
---

# Learning to summarize with human feedback

The article describes collecting pairwise human preference labels on summaries, training a reward model, and then optimizing the summarization model with reinforcement learning. OpenAI reported that its 1.3B-parameter feedback-trained model outperformed a 12B-parameter purely supervised model in labeler evaluations, and, after training on Reddit data, transferred to CNN/DailyMail news summarization without further fine-tuning. The study also found that over-optimizing the reward model degrades actual summary quality.

## Practical use

Provides a complete research paradigm for human-feedback training and demonstrates the importance of labeler quality management, length control, and checks for reward over-optimization.

## Evidence and limitations

Results depend on specific labeler preferences, and beating dataset reference summaries does not equal reaching top human quality; models still fabricate or exhibit bias, and there was no direct comparison against equally-budgeted high-quality demonstration training.

[Source](https://openai.com/index/learning-to-summarize-with-human-feedback)
