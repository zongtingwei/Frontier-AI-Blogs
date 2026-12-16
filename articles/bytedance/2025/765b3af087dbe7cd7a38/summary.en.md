---
article_id: 765b3af087dbe7cd7a38
source_content_hash: c481e46618a23ee346f79e36719dae3b8c8b782f14bd8ac63c99e2cecb2bc163
source_summary_hash: 8e99f65f5b1e91a5f69b91d8f874e3d6300bff5a3a1fcb2593e5680d4f6b6c5e
generated_at: '2026-12-16T04:24:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: UI-TARS achieves scores of 24.6 with 50 steps and 22.7 with 15 steps,
  outperforming Claude’s 22.0 and 14.9 respectively
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:25:57+00:00'
  input_hash: 52199c2bc9cebc6a6bf0259d812c4d60a24959949a7b2e0422a774e29d66c3ef
---

# UI-TARS: Pioneering Automated GUI Interaction with Native Agents

UI-TARS is an end-to-end native GUI agent model, built by ByteDance Seed with Tsinghua University, that takes only screenshots as input and mimics keyboard/mouse actions. Based on Qwen-2-VL (7B and 72B), it is trained with about 50B tokens over three stages (continued pretraining, annealing, DPO), with innovations spanning five classes of GUI perception tasks, a unified cross-platform action space, System-2 reasoning injected from about 6 million GUI tutorials, and online trajectory collection across hundreds of VMs with reflection fine-tuning and DPO leveraging error samples. Evaluations report state-of-the-art results on 10+ GUI agent benchmarks: OSWorld 24.6 (50 steps) and 22.7 (15 steps) versus Claude Computer-Use's 22.0 and 14.9; AndroidWorld 46.6 versus GPT-4o's 34.5; ScreenSpot Pro 38.1. Ablations show System-2 reasoning underperforms System-1 in-domain at single-sample (Bo1) settings but offers clear advantages with multi-sample sampling and out-of-domain (AndroidWorld) scenarios.

## Practical use

Useful for understanding the pure-vision end-to-end GUI agent approach: perception data construction, unified action space design, thought annotation (ActRe and bootstrapping), online trajectory bootstrapping with reflection tuning/DPO, plus an evolution overview of GUI agents and benchmarks. The model and code are open-sourced for reproduction or building GUI automation systems.

## Evidence and limitations

All performance figures are author-reported benchmark evaluations; OSWorld is a simulated environment with scores averaged over 3 runs, so reliability in real production settings may differ. Baseline configurations for Claude and GPT-4o were set by the authors, no large-scale real-user deployment results are given, and the impact of annotation quality and cost in DPO and reflection tuning is not fully quantified.

[Source](https://arxiv.org/pdf/2501.12326)
