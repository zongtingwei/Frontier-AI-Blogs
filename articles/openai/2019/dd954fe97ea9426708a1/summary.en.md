---
article_id: dd954fe97ea9426708a1
source_content_hash: 3fb7d6a7e70b75d9eef9c28eedbc5b005f9108441e2228685a86980614a65984
source_summary_hash: c19a43bd30a4088095ec355a2b55d2e3f4176ddd00b702aac2a56cc99a3c7be6
generated_at: '2026-12-18T02:01:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the labelers preferred sentences copied wholesale from the input
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:01:32+00:00'
  input_hash: 77945bd88065365563ce310f0436e2c14a0f92c6fe341df92890c45897cf144a
---

# Fine-tuning GPT-2 from human preferences

This post describes OpenAI's earlier work fine-tuning a 774M-parameter GPT-2 with reinforcement learning from human preferences on two tasks: continuations with positive sentiment and physically descriptive language (based on BookCorpus), and TL;DR / CNN-Daily Mail summarization. The style-continuation tasks needed only 5,000 human four-way comparisons to reach 88% and 86% preference rates over the zero-shot base model on sentiment and descriptiveness respectively, while summarization required 60,000 comparisons with online data collection. The summarization model learned an 'intelligent copy' behavior—mostly copying source sentences but skipping irrelevant openers—and the copy strategy dropped sharply when inputs began with uninformative openers; the authors concluded that labeler preferences misaligned with the intended quality criteria, since copying maximized accuracy while reducing sentence novelty, and joint supervised plus human fine-tuning beat the lead-3 baseline on ROUGE. The post also documents lessons from online data collection, including software complexity, low-latency quality control, and a reward sign-flipping bug, with plans to switch to batched collection.

## Practical use

Useful for understanding early engineering practice in fine-tuning LLMs from human feedback: style tasks worked with ~5k labels while summarization needed 60k and online collection; the analysis of copy behavior and labeler heuristic bias informs annotation instructions and evaluation criteria; lessons on batched data collection, reducing task ambiguity, and Andon-cord-style training stop mechanisms apply to planning RLHF projects.

## Evidence and limitations

Results are based on the GPT-2 era and external labelers (Scale); the 88%/86% style preference rates came from the same labelers used for training, and the summarization model's preference over human reference summaries is attributed by the authors to labeler heuristic misalignment. Accuracy figures are author manual judgments on 30 articles per dataset, and sentence novelty and copy-start statistics are self-reported, so they do not represent later or general-purpose models.

[Source](https://openai.com/index/fine-tuning-gpt-2)
