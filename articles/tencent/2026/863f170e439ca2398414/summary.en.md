---
article_id: 863f170e439ca2398414
source_content_hash: cbacf9f9cfcd9acebb884505d7b06d8877a8226027885dd80e532e74ebee8569
source_summary_hash: 4eb7fad3d9fbf3e57f008f6e99ad181ff99dd741990540ce093774e3e91290eb
generated_at: '2026-11-16T07:28:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GradLoc reveals that anomalies stem from semantically coherent tokens
  with pathological numerical properties
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:28:38+00:00'
  input_hash: 1b053d3bbd47a15155e02790b62f53360bb7ecfbc744135c1946e192a43c9d11
---

# GradLoc: Stabilizing RLVR Training via Token-level Gradient Diagnosis and Layerwise Clipping

Tencent Hunyuan's blog addresses training crashes in RLVR caused by gradient spikes and introduces GradLoc, a distributed binary-search tool that localizes global gradient spikes to specific tokens with O(log N) complexity. Diagnosis reveals two anomaly types: Type A is train-inference inconsistency (token- or sequence-level IS ratios deviating from 1, mitigable with TokenClip and SeqClip), while Type B is newly identified layerwise gradient heterogeneity, where tokens with IS ratios near 1 still show gradient explosions in a few shallow layers. Based on this, the blog proposes LayerClip, layer-adaptive clipping using per-layer EMA/sliding-window statistics to avoid suppressing healthy layers, and reports that applying the three methods progressively on Qwen3-4B-Instruct stabilizes training, with a theoretical analysis of localization success (high-dimensional binary search works when model dimension far exceeds tokens per batch).

## Practical use

Directly useful for engineering and research teams doing large-scale RL with RLVR/GRPO: the four-stage GradLoc localization workflow, aggregation-scale-adaptive threshold derivation, and LayerClip implementation ideas are reusable; the open-source repo Tencent-Hunyuan/GradLoc is available, and the blog unifies TIS, ICEPOP, and SeqClip under a generalized objective for easy comparison of clipping strategies.

## Evidence and limitations

Experiments mainly use Qwen3-4B-Instruct with a GRPO objective, and stability/performance gains are official self-reported results not covering other model scales or algorithm combinations. The cause of Type B heterogeneity is only hypothesized (e.g., stale data amplification or transient attention-head instability), LayerClip treats symptoms rather than root causes, and the theoretical theorems rely on Gaussian gradient assumptions that may not hold in practice.

[Source](https://hunyuan.tencent.com/blog/100015)
