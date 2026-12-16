# UI-TARS: Pioneering Automated GUI Interaction with Native Agents

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/999d01bdd86eb39df1c322d7ab2a48f9f10d8f8a6cb2af913591612712b3964e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-01-21

UI-TARS is an end-to-end native GUI agent model, built by ByteDance Seed with Tsinghua University, that takes only screenshots as input and mimics keyboard/mouse actions. Based on Qwen-2-VL (7B and 72B), it is trained with about 50B tokens over three stages (continued pretraining, annealing, DPO), with innovations spanning five classes of GUI perception tasks, a unified cross-platform action space, System-2 reasoning injected from about 6 million GUI tutorials, and online trajectory collection across hundreds of VMs with reflection fine-tuning and DPO leveraging error samples. Evaluations report state-of-the-art results on 10+ GUI agent benchmarks: OSWorld 24.6 (50 steps) and 22.7 (15 steps) versus Claude Computer-Use's 22.0 and 14.9; AndroidWorld 46.6 versus GPT-4o's 34.5; ScreenSpot Pro 38.1. Ablations show System-2 reasoning underperforms System-1 in-domain at single-sample (Bo1) settings but offers clear advantages with multi-sample sampling and out-of-domain (AndroidWorld) scenarios.

## Practical use

Useful for understanding the pure-vision end-to-end GUI agent approach: perception data construction, unified action space design, thought annotation (ActRe and bootstrapping), online trajectory bootstrapping with reflection tuning/DPO, plus an evolution overview of GUI agents and benchmarks. The model and code are open-sourced for reproduction or building GUI automation systems.

## Evidence and limitations

All performance figures are author-reported benchmark evaluations; OSWorld is a simulated environment with scores averaged over 3 runs, so reliability in real production settings may differ. Baseline configurations for Claude and GPT-4o were set by the authors, no large-scale real-user deployment results are given, and the impact of annotation quality and cost in DPO and reflection tuning is not fully quantified.

[Source](https://arxiv.org/pdf/2501.12326)
