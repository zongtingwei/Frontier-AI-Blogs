---
article_id: 652ef59c836640dae721
source_content_hash: 84082863e7f3cbf11e6d379db0d15e0f3a2df6c62b0affaf2067fd218475e969
source_summary_hash: eac2cd164783b4f1a9242c889c37ef835f19c759292bfb2ec5d663160b1dd548
generated_at: '2026-11-16T08:45:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieves over 70% on SWE-Bench Verified using the SWE-Agent scaffold
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:42+00:00'
  input_hash: 29fbeac358199e07bb94ebe2efe97688cee24b47b879dc382514c0cf494602ac
---

# Qwen3-Coder-Next: Pushing Small Hybrid Models on Agentic Coding

Qwen3-Coder-Next is an open-weight coding model built on Qwen3-Next-80B-A3B-Base (hybrid attention plus MoE, 3B active parameters), targeted at coding agents and local development. The training pipeline scales agentic training signals via continued pretraining on verifiable coding tasks in executable environments, high-quality trajectory SFT, domain expert training, and distillation, emphasizing long-horizon reasoning, tool use, and recovery from execution failures. The vendor reports over 70% on SWE-Bench Verified with the SWE-Agent scaffold, improved SWE-Bench Pro scores with more agent turns, and efficiency on par with models having 10–20x more active parameters.

## Practical use

Useful for evaluating the feasibility and cost-benefit tradeoffs of small-active-parameter MoE models for locally deployed coding agents; its agentic training recipe (executable environment feedback, expert distillation) is a reference for training coding agents; reported results on SWE-Bench, TerminalBench 2.0, and Aider enable horizontal comparison.

## Evidence and limitations

Main data comes from vendor-reported benchmarks and official claims; test configurations, scaffold versions, and baseline comparison conditions need verification against the technical report. The 'comparable to larger models' claim is based on specific benchmarks and does not generalize to all tasks, and the vendor itself notes room for improvement.

[Source](https://qwen.ai/blog?id=qwen3-coder-next)
