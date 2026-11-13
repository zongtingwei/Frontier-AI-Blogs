---
article_id: 2f2d250f7b2e219f5b56
source_content_hash: e83df3a5c651b4d103eb3a7df33c610cd593708bc5dfd4827c89eb31210cb4b6
source_summary_hash: 8d487cf6b0f5c69a8668c2ae4f250ee49f8007118d221da15113511c01521526
generated_at: '2026-11-13T10:50:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We found that agents strongly overfit to small training sets in almost
  all environments.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:09+00:00'
  input_hash: badc923dd8a11de4403f6755a3f330a17c9b55b8820c122fe1a55f5a751a1c93
---

# Procgen Benchmark

Procgen Benchmark comprises 16 procedurally generated environments that measure both sample efficiency and generalization in reinforcement learning by generating separate training and test levels. Training with PPO across different level counts, the authors found agents strongly overfit to small training sets in almost all environments, with some requiring up to 10,000 levels to close the generalization gap. Fixed level orderings can create an illusion of training progress, while randomized testing reveals agents have not mastered the overall level distribution.

## Practical use

A concrete reference for RL evaluation design: separating training from unseen levels, varying training-set diversity, and avoiding judging mastery by training reward alone.

## Evidence and limitations

Results come from the paper's game environments and specified training setups; the opening 500–1000-level generalization observation does not mean the gap is fully eliminated, and extension to more complex tasks remains an expectation.

[Source](https://openai.com/index/procgen-benchmark)
