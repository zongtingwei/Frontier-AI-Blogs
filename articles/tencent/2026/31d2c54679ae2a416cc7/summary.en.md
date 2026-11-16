---
article_id: 31d2c54679ae2a416cc7
source_content_hash: 80a1891a091d068d29a1b2f462f06238491e8c800b70fef9b007ec2550932db8
source_summary_hash: 3f43186f76f506b0118728ab304ba3638c9a52a7d967560bfc83b617534a0424
generated_at: '2026-11-16T07:19:37+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: A larger batch reduces time-to-target only when $r_q>r_N$.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:20:33+00:00'
  input_hash: a4d334ed94d911f3f998b00c39fc80975b29979a2c214acedada6c9f50917c6d
---

# When Larger Batches Speed Up LLM Reinforcement Learning: Tencent Hunyuan's Analysis of Sample and System Efficiency

The blog expresses RL training efficiency as the product of sample efficiency and system efficiency: larger batches reduce time to the same validation target only when throughput gains exceed the additional sample cost. Experiments with GRPO on Qwen3-30B-A3B and PPO on an internal 3B model, using square-root learning-rate rescaling, maintained approximately constant per-sample learning effectiveness over a limited batch-size range. In GRPO, increasing P from 128 to 1024 reduced training time to 0.71 times the baseline without adding GPUs, but P=2048/4096 increased sample requirements by 60% and made training slower.

## Practical use

The blog offers a practical two-stage process for choosing RL batch sizes: first retune the learning rate and compare learning curves at equal cumulative response counts to estimate the sample-cost ratio r_N, then measure end-to-end throughput q and choose the feasible configuration that maximizes q/r_N. This can help avoid slowdowns from indiscriminately increasing batch size.

## Evidence and limitations

The findings come from experiments with specific models, GRPO/PPO, and in-house infrastructure; the batch-size range over which per-sample learning remains stable and the throughput gains depend on the model, task, and hardware. Learning-curve alignment is approximate, actor and critic gradient norms scale differently, and transfer across architectures and models remains to be studied.

[Source](https://hunyuan.tencent.com/blog/100116)
