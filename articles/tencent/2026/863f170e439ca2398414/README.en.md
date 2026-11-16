# GradLoc: Stabilizing RLVR Training via Token-level Gradient Diagnosis and Layerwise Clipping

[Tencent Hunyuan blogs](../../../../indexes/en/tencent/README.md) · [Browse by year](../../../../indexes/en/tencent/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-13

Tencent Hunyuan's blog addresses training crashes in RLVR caused by gradient spikes and introduces GradLoc, a distributed binary-search tool that localizes global gradient spikes to specific tokens with O(log N) complexity. Diagnosis reveals two anomaly types: Type A is train-inference inconsistency (token- or sequence-level IS ratios deviating from 1, mitigable with TokenClip and SeqClip), while Type B is newly identified layerwise gradient heterogeneity, where tokens with IS ratios near 1 still show gradient explosions in a few shallow layers. Based on this, the blog proposes LayerClip, layer-adaptive clipping using per-layer EMA/sliding-window statistics to avoid suppressing healthy layers, and reports that applying the three methods progressively on Qwen3-4B-Instruct stabilizes training, with a theoretical analysis of localization success (high-dimensional binary search works when model dimension far exceeds tokens per batch).

## Practical use

Directly useful for engineering and research teams doing large-scale RL with RLVR/GRPO: the four-stage GradLoc localization workflow, aggregation-scale-adaptive threshold derivation, and LayerClip implementation ideas are reusable; the open-source repo Tencent-Hunyuan/GradLoc is available, and the blog unifies TIS, ICEPOP, and SeqClip under a generalized objective for easy comparison of clipping strategies.

## Evidence and limitations

Experiments mainly use Qwen3-4B-Instruct with a GRPO objective, and stability/performance gains are official self-reported results not covering other model scales or algorithm combinations. The cause of Type B heterogeneity is only hypothesized (e.g., stale data amplification or transient attention-head instability), LayerClip treats symptoms rather than root causes, and the theoretical theorems rely on Gaussian gradient assumptions that may not hold in practice.

[Source](https://hunyuan.tencent.com/blog/100015)
