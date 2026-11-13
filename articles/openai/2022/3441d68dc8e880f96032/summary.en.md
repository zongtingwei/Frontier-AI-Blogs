---
article_id: 3441d68dc8e880f96032
source_content_hash: 60d6cffbd8910c3f25dad3e163c545122cf9183faa101348eea34338d09efbe7
source_summary_hash: c62348187db8b2625e2d764b5ec9e7d8f4f093b1a66bea3838bb46c5cd101b0f
generated_at: '2026-11-13T15:28:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we can train an inverse dynamics model accurate enough to label a huge
  unlabeled source of online data
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 341cd6d78b30a0b022201cec947399f35210c43dfbdcaba62f1662f5252f8c61
---

# Video PreTraining (VPT): Learning to Act by Watching Unlabeled Online Videos

VPT extends internet-scale pretraining to sequential decision-making: a noncausal inverse dynamics model (IDM), trained on approximately 1,962 hours of action-labeled contractor data, generates action pseudo-labels for approximately 70,000 hours of clean Minecraft clips selected from roughly 270,000 hours of online video, enabling behavioral cloning of a 0.5B-parameter behavioral prior. The IDM achieves 90.6% keypress accuracy and mouse-movement R² of 0.97 on held-out validation data, is approximately two orders of magnitude more data-efficient than direct behavioral cloning, and approaches saturation with only about 100 hours of labeled training data; the base VPT model can chop trees and craft planks and crafting tables zero-shot, averaging 0.19 crafting tables per 60 minutes versus contractors' 5.44. Behavioral-cloning fine-tuning enables wooden and stone tool crafting, while subsequent RL fine-tuning with an auxiliary KL loss against the pretrained policy to counter catastrophic forgetting yields 10-minute episode success rates of 2.5% for crafting a diamond pickaxe, approximately 20% for obtaining diamonds, and over 80% for crafting an iron pickaxe—described as reaching or exceeding human controls, whose respective rates were 12%, 15%, and 57%; the report releases contractor data, model weights, and the Minecraft environment.

## Practical use

The report provides a complete recipe and concrete measurements for converting unlabeled video into action-labeled data, training behavioral priors, and combining them with RL fine-tuning, offering a reference for action-label-scarce sequential decision tasks such as robotics and computer operation. The released data and weights support replication and further research.

## Evidence and limitations

The results are confined to Minecraft and a single training run, with the paper citing compute constraints for the lack of repeated runs; RL experiments use a smaller 248M-parameter model, diamond-pickaxe crafting succeeds only 2.5% of the time, and comparisons with prior work using simplified action spaces are limited. Text conditioning is preliminary and, by the report's own assessment, offers too little control for practical use; data cleaning and pseudo-label quality depend on the IDM, and zero-shot performance remains far below that of skilled human players.

[Source](https://arxiv.org/pdf/2206.11795)
