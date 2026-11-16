---
article_id: e23d26b89975b35b5ddd
source_content_hash: 25ea461e19eea6f896a54c85be9e0caffe6f9175091275d5657b4048dbf79cde
source_summary_hash: 1eaa894ee93d3984d8e8617dd7bf7b6b706c41f95495eabd35d1a7da0ce56a65
generated_at: '2026-11-16T11:12:41+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: we optimise for throughput instead of latency
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:41+00:00'
  input_hash: e034c39310e99ff82fdecd934f4ed2ca7af12eaa2d9de89c16db016c99e4e182
---

# DeepMind Uses Unity and dm_env_rpc for Reproducible Research Environments

The blog describes DeepMind’s use of Unity at the time to build varied research environments, citing its physics simulation, modern rendering, C# scripting, multiplatform support, and continued development. Rather than using ML-Agents, which targets turning existing games into learning environments, the team used dm_env_rpc for heterogeneous environments at scale. Unlike conventional games, the research setup optimized throughput rather than latency, ran multiple instances, and tolerated garbage-collection stalls; dm_env_rpc defined the environment-agent data boundary, while Docker packaging of precompiled binaries reduced reproduction problems caused by compiler or operating-system differences.

## Practical use

It offers engineering considerations for selecting simulation engines, designing multi-instance reinforcement-learning interfaces, and releasing containerized environments for independent experimental verification.

## Evidence and limitations

The article explains DeepMind’s own engineering choices without quantitative comparisons showing Unity’s superiority. Containerization was described as more reliable than source release alone, not as eliminating all reproducibility differences or validating research conclusions.

[Source](https://deepmind.google/blog/using-unity-to-help-solve-intelligence)
