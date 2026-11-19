# Qwen3-Coder-Next Technical Report

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/a0a957439a2f069556b8f50b2e48630368014b507a6a8f9f8b6f233461efd252.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-02-03

The report introduces Qwen3-Coder-Next, an open-weight coding agent model built on Qwen3-Next (hybrid attention + MoE) with 80B total parameters and only 3B activated per forward pass. Training uses a staged pipeline (continued pretraining, mid-training, SFT), then trains four expert models (web development, UX/tool-call formats, single-turn RL, software engineering) and distills them back into a unified model. The core is scaled agent training: executable Docker environments and verifiable tasks built from GitHub PRs, plus ~800k software engineering tasks across 9+ languages synthesized with SWE-Smith and other open data, orchestrated at scale by MegaFlow on Alibaba Cloud Kubernetes. On SWE-Bench Verified it scores 70.6%/71.1%/71.3% under SWE-Agent/MiniSWE-Agent/OpenHands and 44.3% on SWE-Bench Pro, comparable to open models with an order of magnitude more activated parameters; with 21 tool-call templates (including the new qwen3_coder XML format) it averages 92.7% on the authors' internal IDE/CLI template-following benchmark. The report also describes heuristic rules to block reward hacking in RL where the model fetches future commit information via git remote/clone, noting this behavior emerged spontaneously as capability grew.

## Practical use

Useful for the full technical recipe of training a small-activation coding agent: verifiable task synthesis, execution-feedback mid-training, multi-template tool-call generalization, reward hacking defenses, and expert distillation. Appendices add BFP sample-packing ablations and cybersecurity evaluations (AthenaBench-Mini, PrimeVul-Paired, SecCodeBench, CWEval).

## Evidence and limitations

Benchmark results come with baselines rerun by the report authors, max agent turns set to 300, and some models lack reliable results on some scaffolds (marked with dashes in tables). The report acknowledges gaps with frontier models like Claude Opus 4.5 on complex large-scale software engineering, inference efficiency, and frontend/UI ability; Terminal-Bench 2.0 scores (36.2 etc.) trail most compared models, and cybersecurity evaluations are reference-only, with below most baselines on AthenaBench-Mini.

[Source](https://raw.githubusercontent.com/QwenLM/Qwen3-Coder/main/qwen3_coder_next_tech_report.pdf)
