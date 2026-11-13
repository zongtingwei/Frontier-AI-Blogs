---
article_id: 9e7f2dbe5f93a5d5e4a2
source_content_hash: 4c17524970a6dd8d45262060cdbd8402b33aac3da6afafeb60f8a9bfbc802be9
source_summary_hash: 3c3b4adcf0af7a79fe2290d71ba138513de9593aafdfac0b000f52a11ca034e4
generated_at: '2026-11-13T15:28:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: when there are less than 4,000 training levels
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 323f1918fb81d8bd9016b54a9308a240a747f730d84457c13d4e7985dea8bd6b
---

# CoinRun: Quantifying Generalization and Overfitting in Reinforcement Learning (Technical Report)

To address overfitting obscured by using the same environment for training and testing, the report introduces the procedurally generated CoinRun environment with explicitly separated training and test levels: after 256M PPO training timesteps, overfitting is pronounced below approximately 4,000 training levels and remains detectable at 16,000, while an unlimited stream of random levels performs best, with Nature-CNN test completion rates of approximately 66.79% after training on 100 levels versus 90.04% with unlimited levels. IMPALA-CNN outperforms Nature-CNN at every training-set size, and the deeper IMPALA-Large improves generalization further; L2 regularization, optimal at w=10^-4, dropout, optimal at p=0.1, modified Cutout augmentation, and batch normalization all narrow the generalization gap, with combined augmentation, batch normalization, and L2 slightly outperforming individual methods, while stochasticity introduced through ε-greedy action selection or larger entropy bonuses yields even greater gains. Similar findings hold in CoinRun-Platforms, trained for 2B timesteps with overfitting persisting to approximately 4,000 levels, and RandomMazes, where a substantial gap remains even with 20,000 training levels, suggesting that tasks requiring memory and recurrence through LSTMs are harder to generalize on.

## Practical use

CoinRun, CoinRun-Platforms, and RandomMazes provide three benchmarks and protocols for quantifying RL overfitting through fixed training-level sets and zero-shot testing. The reported measurements help estimate necessary training-environment scale and identify architectures, such as deeper residual CNNs, and regularization or stochasticity methods that can narrow generalization gaps.

## Evidence and limitations

Conclusions are based on three purpose-built procedural environments and PPO, and the report notes that benefits from added stochasticity vary substantially depending on whether environment dynamics are already stochastic; gains from combining regularizers are modest, and the poor results from combining ε-greedy exploration or high entropy bonuses with other regularizers remain unexplained. Findings of weaker LSTM generalization on memory-dependent tasks are empirical observations confined to these environments, with applicability to more complex environments left for future validation.

[Source](https://arxiv.org/pdf/1812.02341)
