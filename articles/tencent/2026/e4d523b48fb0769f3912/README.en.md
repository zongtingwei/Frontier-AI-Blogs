# Hyra: A simple yet effective scaffold for general discovery

[Tencent Hunyuan blogs](../../../../indexes/en/tencent/README.md) · [Browse by year](../../../../indexes/en/tencent/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-21

Tencent Hunyuan introduces Hyra, a lightweight general-purpose auto-research scaffold following the Bitter Lesson principle. It runs an asynchronous producer-consumer loop between a Context Agent (maintaining an experience library and generating inspiration context) and multiple Proposal Agents; tasks without an evaluator can upgrade to a two-layer loop where the evaluator and solutions co-evolve. The blog reports that Hyra-1.0 beats the reported results on three Recursive public-setting benchmarks (NanoChat, NanoGPT Speedrun, SOL-ExecBench; e.g., NanoChat validation BPB 0.9015), refreshes known best on 29 of 55 public math problems, and shows examples including sunspot prediction, a 15-parameter addition Transformer, qubit routing, drug molecule screening, Othello AI, 3D modeling, and music composition.

## Practical use

Useful for learning scaffold design ideas for automated research agents (experience library, inspiration context, two-layer evaluation loop) and the lesson that reward hacking requires co-evolving evaluators. The three benchmarks use the Recursive public setting for direct comparison and reproduction, and result artifacts are open-sourced on its GitHub repository.

## Evidence and limitations

The content is Tencent's self-reported official introduction, with benchmark figures as blog-reported numbers. The drug candidates are early simulated screening based only on binding and developability scores without wet-lab validation; most scientific discoveries and demos are preliminary, and the math problem results are known-best constructions rather than proofs.

[Source](https://hunyuan.tencent.com/hyra)
