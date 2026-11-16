---
article_id: e5b413fc312deb5273aa
source_content_hash: ebdf6ecff30fe6f9ef40dc6bd6ebd69165fb9d4666278b051494bb1482967f48
source_summary_hash: 285269dab629ec82d5083e6ee5d1b5f5c37f8b50e5272cece240a0fcd6b425ab
generated_at: '2026-11-16T15:50:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Chip Placement with Deep Reinforcement Learning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 11c8eb2ea435bd7ddfe234a19d43254462f8417288dce99a8706fc32ed971e0d
---

# Chip Placement with Deep Reinforcement Learning

This technical report frames chip macro placement as a reinforcement learning problem: a policy network places macros (e.g., SRAMs) in descending size order with topological sorting, then places standard cells clustered via hMETIS using force-directed placement; the reward is a negative weighted sum of approximate wirelength (HPWL) and congestion (congestion weight λ=0.01, density threshold 0.6 as a hard constraint), trained with PPO. To enable cross-chip transfer, a graph neural network is first trained supervised on 10,000 placement samples (2,000 per netlist across 5 accelerator netlists) to predict the reward, then used as the policy network's encoder; growing the pretraining set from 2 to 20 TPU blocks improved zero-shot and fine-tuned quality, converged over 30 hours faster than training from scratch, and cut training time 8x. On 5 unseen TPU target blocks, the method achieved on average 14.4% lower wirelength and 24.1% lower congestion than simulated annealing under the same CPU budget; with macro placements fixed, commercial EDA tools showed it matched or beat RePlAce and human expert layouts on WNS, area, power, and wirelength (RePlAce's blocks 1, 2, 3 failed congestion or timing), taking 3–6 hours versus weeks for the manual flow.

## Practical use

Useful for understanding how RL plus graph neural networks achieve domain adaptation to accelerate chip macro placement: supervised reward prediction provides a transferable netlist encoder, zero-shot inference produces an initial placement in under 1 second, and per-block wirelength/congestion weights are adjustable. These design details are a reference for learning-based placement in EDA and transfer learning in combinatorial optimization.

## Evidence and limitations

Evaluation is mainly on internal Google TPU blocks (memory subsystems, compute units, control logic), with design details withheld for confidentiality; the reward is an approximate proxy, and real PPA depends on commercial EDA tool assessment. RePlAce converges faster (1–3.5 hours), standard cell placement still uses simple force-directed methods, and the report acknowledges partitioning, row/column selection, and placement ordering could be further optimized.

[Source](https://arxiv.org/pdf/2004.10746)
