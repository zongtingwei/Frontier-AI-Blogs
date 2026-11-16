---
article_id: e4d523b48fb0769f3912
source_content_hash: c3b552fb04c5ff3745ea89a1b3472af733934e67510488f23d1b9b5829d21d08
source_summary_hash: 2a2a7ed699bfbcaaeb54d987f5cef7786a6726065ef5adc0a3ab67964a86e13c
generated_at: '2026-11-16T07:19:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: keep the framework lightweight and simple, while giving agents a broad
  action space
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:20:31+00:00'
  input_hash: b607dbd06566e1e6ce264c736ae8f0bc872667fa681c46ccf9c130069a107cd1
---

# Hyra: A simple yet effective scaffold for general discovery

Tencent Hunyuan introduces Hyra, a lightweight general-purpose auto-research scaffold following the Bitter Lesson principle. It runs an asynchronous producer-consumer loop between a Context Agent (maintaining an experience library and generating inspiration context) and multiple Proposal Agents; tasks without an evaluator can upgrade to a two-layer loop where the evaluator and solutions co-evolve. The blog reports that Hyra-1.0 beats the reported results on three Recursive public-setting benchmarks (NanoChat, NanoGPT Speedrun, SOL-ExecBench; e.g., NanoChat validation BPB 0.9015), refreshes known best on 29 of 55 public math problems, and shows examples including sunspot prediction, a 15-parameter addition Transformer, qubit routing, drug molecule screening, Othello AI, 3D modeling, and music composition.

## Practical use

Useful for learning scaffold design ideas for automated research agents (experience library, inspiration context, two-layer evaluation loop) and the lesson that reward hacking requires co-evolving evaluators. The three benchmarks use the Recursive public setting for direct comparison and reproduction, and result artifacts are open-sourced on its GitHub repository.

## Evidence and limitations

The content is Tencent's self-reported official introduction, with benchmark figures as blog-reported numbers. The drug candidates are early simulated screening based only on binding and developability scores without wet-lab validation; most scientific discoveries and demos are preliminary, and the math problem results are known-best constructions rather than proofs.

[Source](https://hunyuan.tencent.com/hyra)
