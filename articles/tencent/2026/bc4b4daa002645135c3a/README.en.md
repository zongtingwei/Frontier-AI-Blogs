# From LR to ELR: Controlling Directional Updates in Pretraining with Effective Learning Rate

[Tencent Hunyuan blogs](../../../../indexes/en/tencent/README.md) · [Browse by year](../../../../indexes/en/tencent/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-06

Tencent Hunyuan's blog uses angular update size (AUS) to measure directional changes in normalized weights and proposes controlling AUS directly through effective learning rate (ELR), η·||Opt||/||w||; its derivation shows that Hyperball's learning rate (LR) implicitly acts as ELR, and replaying a baseline optimizer's AUS trajectory as Hyperball's LR schedule reproduces nearly identical loss curves. ELR also improves multi-power-law (MPL) loss predictions and transfers more consistently than LR across GPT-2 width and depth scaling sweeps; based on two-phase AUS dynamics—an early high peak after a short warmup, followed by decay shaped by the LR schedule—the blog proposes a minus-square-root schedule, with MuonH-msqrt reaching the 3.28 validation-loss target in 3175 steps on modded-nanoGPT Track 3, 75 fewer than the previous MuonH-linear record, while the separate PR #345 reports MuonH-power reaching the same target in 3150 steps using the same peak and power decay with an exponent of 0.4. In 6B-MoE training on approximately 32.7B tokens and across a scaling ladder, MuonH-msqrt achieves the lowest validation loss at the compute budgets tested, but its fitted scaling slope is slightly shallower, and extrapolation suggests its advantage may disappear at larger compute budgets.

## Practical use

The post helps optimizer designers understand LR's limitations for scale-invariant weights and analyze training dynamics through ELR and AUS. Its minus-square-root and piecewise-linear schedule formulas, derivations relating AUS to weight norms, and warmup and peak-value sweeps provide practical references for schedule design in Muon and Hyperball experiments.

## Evidence and limitations

The conclusions mainly come from company-reported GPT-2 (124M), 6B-MoE, and modded-nanoGPT experiments involving specific optimizers (Muon, MuonH, and Hyperball) and schedules; ELR schedules do not transfer reliably across training horizons, and the transferability of piecewise-linear schedules remains an open question. The loss-prediction comparison uses the same schedule family, with MPL generalization across schedules addressed in external work, and the post does not state whether the 6B-MoE results received independent external validation.

[Source](https://hunyuan.tencent.com/elr)
