---
article_id: e7232d52f37fd859a2ad
source_content_hash: adb0c1dff49ceddcec87848171bf72513d9c12b07fd5f70cadeb6d87cf155623
source_summary_hash: e3d22b70bd5abb993516baf328c90c9cb73da3aab7f1984be9ca413ad0809e2f
generated_at: '2026-12-22T07:17:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude Fable 5.1 and Claude Mythos 5.1 are the same model, but with
  different levels of safeguards
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T07:18:20+00:00'
  input_hash: 2bfa3ecf834613f991ad166faf5205c4fa035c76d4653187ccb6ae62cd186761
---

# Claude Fable 5.1 and Mythos 5.1: Improved Coding and Science Capabilities, Price Cuts, and Updated Safety Mechanisms

Anthropic released Claude Fable 5.1 and Mythos 5.1 (the same model with different safeguard levels). Fable 5.1 cuts cache-read pricing by 75% ($0.25 per million tokens), reducing typical workload costs by ~25% and agentic-task costs by up to ~45%; it scores 52.6% on Terminal-Bench-Science 0.1, 55.8% on Terminal-Bench 4.0, and 73.4% on CursorBench 3.2.0. On the science side, Mythos 5.1 designed high-affinity binders for 12 protein targets (hit rate near 50%), and Fable 5.1 generated a high-resolution elevation map of Venus, sped up open-source model GPU inference by up to 2.5x, with results externally wet-lab validated. The post also covers the EFS enterprise privacy offering, more precise biology and cybersecurity safeguards, anti-distillation mechanisms, and EU AI Act watermarking compliance.

## Practical use

Useful for understanding this release's specific benchmark performance in coding, knowledge work, and science tasks, the cost impact of cache pricing changes, and who qualifies for EFS enterprise privacy, the CVP/LSVP trusted-access programs, and the watermark detection API, plus how to apply.

## Evidence and limitations

Performance and cost figures are Anthropic-official or partner-reported evaluations, with some qualitative early-partner feedback; Mythos 5.1 is restricted to vetted US organizations. Protein binder results cover only 12 externally validated targets, GPU speedup is estimated cost savings, and alignment evaluations have limited coverage of long-context and multi-agent settings.

[Source](https://www.anthropic.com/claude-fable-and-mythos-5-1)
