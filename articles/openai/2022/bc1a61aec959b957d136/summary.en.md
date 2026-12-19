---
article_id: bc1a61aec959b957d136
source_content_hash: 186b0b5fc28ebc7ab68ec131932d67ae9fe0f6ec9739ec7f8a1d56f7b344794c
source_summary_hash: d450bb535626bb13c6f903be3a872143e6ce13958e4e93ad69a65baadfb070d5
generated_at: '2026-12-19T06:37:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We trained this model using Reinforcement Learning from Human Feedback
  (RLHF), using the same methods
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:44+00:00'
  input_hash: 5e1f5e037ccb500b31e16f69608f9ca90db2e8423af1c8473fde59f7e9759a9a
---

# Introducing ChatGPT

This post introduces ChatGPT, a model that interacts in a conversational format and is a sister model to InstructGPT. It can answer follow-up questions, admit mistakes, challenge incorrect premises, and refuse inappropriate requests. Training used RLHF: human trainers wrote both sides of dialogues for supervised fine-tuning, ranked model response quality to train a reward model, and iterated with Proximal Policy Optimization; the model is built on the GPT-3.5 series and completed training in early 2022. Officially acknowledged limitations include generating plausible but incorrect answers, sensitivity to input phrasing, verbose responses, guessing on ambiguous questions rather than asking for clarification, sometimes responding to harmful instructions or exhibiting bias, and use of the Moderation API to warn or block unsafe content.

## Practical use

Useful for understanding ChatGPT's positioning at launch, its three-step training pipeline (supervised fine-tuning, reward model, PPO), and the official limitations list given at release.

## Evidence and limitations

It is an official introduction from the 2022 research preview stage, and the model has since evolved substantially. The limitations are self-reported by the company, with no quantitative evaluation data provided.

[Source](https://openai.com/index/chatgpt)
