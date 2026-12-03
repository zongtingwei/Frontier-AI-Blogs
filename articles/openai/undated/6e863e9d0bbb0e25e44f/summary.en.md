---
article_id: 6e863e9d0bbb0e25e44f
source_content_hash: d8134f9449ba56f5130885389b2d741e9802ebff598ab0ca1a7eb3f99e338f6f
source_summary_hash: b2c6f75abd9df5ef570b53f87a40cdad21e59f9a9b352131679b92cc5a97654a
generated_at: '2026-12-03T02:38:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Fine-Tuning Language Models from Human Preferences
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T02:38:50+00:00'
  input_hash: d23b1083c4a628ef3d5b95b057e296e9a9b309ed3b3857d5dcbdb9e49f507578
---

# Fine-Tuning Language Models from Human Preferences: OpenAI's Reward Learning Technical Report

OpenAI RL-fine-tuned a pretrained GPT-2 (774M parameters) using human preference reward learning: a reward model was trained on human comparisons among four continuations, then optimized with PPO plus a KL constraint to keep the policy close to the original model. On BookCorpus-style continuation, only 5,000 human comparisons gave the fine-tuned model an 86% win rate over zero-shot and 77% over supervised fine-tuning with a sentiment classifier. On CNN/Daily Mail and TL;DR summarization with 60,000 human labels, the model became a 'smart copyist'—almost fully extractive, copying 71% (TL;DR) and 98% (CNN/DM) of sentences wholesale, though skipping irrelevant openings; ROUGE was decent and human evaluations beat supervised baselines and even human reference summaries (96% and 84%), but lagged the lead-3 baseline that copies the first three sentences. The report also documents lessons from online data collection engineering and quality control, reward model overfitting when sharing parameters with the policy, annotation inconsistency from ambiguous tasks, and a reward sign-flip bug that produced harmful outputs.

## Practical use

A detailed early account of full RLHF engineering for language models, covering reward model training, KL regularization, online vs. offline data collection comparisons, and failure lessons. Its finding that copying is easiest to keep truthful, and its summarization reliability analysis, are useful references for faithfulness in generative summarization.

## Evidence and limitations

The summarization model is essentially extractive, and the report itself notes it may have exploited annotators' reliance on simple heuristics, so it may not reflect true summarization quality. Inter-annotator agreement was low (about 38%-44% between authors and annotators), results reflect the era's experimental setup and Scale AI annotation, and the authors note the online-training gap may be partly noise.

[Source](https://arxiv.org/pdf/1909.08593)
