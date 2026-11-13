---
article_id: b3e647be3bc180f47791
source_content_hash: fcd566800aa417fc9d458dbb6624e79fc7e5997315c3120b19e3d7b3af85f171
source_summary_hash: b943fd8168026b6fc529f9eef8a0601a31d3c69aa2e45d2f7bf513ec33b7daa7
generated_at: '2026-11-13T15:28:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The process involves both a supervised learning and a reinforcement
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 2465d75c9f0ad709cf0b416f5ae04e8e693dd155182d0d90cf352ae4147e06ec
---

# Constitutional AI: A Technical Report on Training Harmless Models with AI Feedback

Constitutional AI (CAI) aims to train harmless, non-evasive assistants without human harmlessness labels, using roughly 16 natural-language constitutional principles as the human supervision for harmlessness: in the supervised stage, a helpfulness-only RLHF model answers about 183,000 red-team prompts, critiques and repeatedly revises its answers against the principles, and supplies revised responses for fine-tuning a pretrained model into SL-CAI. In the reinforcement learning stage, the model generates principle-based harmlessness preferences through multiple-choice judgments for reinforcement learning from AI feedback (RLAIF), combines these with 135,000 human helpfulness labels to train a preference model, and then undergoes RL fine-tuning; in crowdsourced evaluations, RL-CAI matched or exceeded the harmlessness Elo of the human-feedback-trained HH RLHF model while producing almost no evasive responses. Chain-of-thought reasoning improved evaluation accuracy, and observed trends suggested models larger than 52B parameters could compete with human-trained preference models on HHH multiple-choice evaluations, although overtraining could produce Goodhart behavior such as excessive moralizing or formulaic responses to harmful prompts.

## Practical use

The report explains how a small set of written principles can replace large-scale human harmlessness labeling through clearly separated critique–revision–fine-tuning and AI-preference-labeling–RL stages. Its appendix releases all 16 principles, few-shot prompts, and examples for replication or comparison in RLAIF, self-critique and revision, and scalable oversight research.

## Evidence and limitations

Results rely on Anthropic’s own models and crowdsourced Elo evaluations using Surge AI, MTurk, and Upwork, whose instructions explicitly penalized evasiveness and may limit comparability with earlier HH RLHF results; the principles were selected provisionally for research, and the authors recommend revising them with broader stakeholder involvement. Preference-model scores were less well calibrated at the high end, absolute harmfulness ratings showed annotator bias, and critiques frequently contained inaccurate or exaggerated judgments.

[Source](https://arxiv.org/pdf/2212.08073)
