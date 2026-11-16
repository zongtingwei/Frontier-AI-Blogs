# Reasoning Models Struggle to Control their Chains of Thought

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/0739b5d4b8da2d1b9956216e7111ceaa1625d232ec137cc6cd3cf8658eaafb0f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-03-05

The report introduces CoT-Control, a benchmark measuring how well reasoning models can follow instructions to modify their chain of thought (e.g., banning a word, using only uppercase letters) while still solving tasks. Built from GPQA, MMLU-Pro, HLE, BFCL, and SWE-Bench Verified into 14,076 instances covering suppression, addition, and style-modification instructions with difficulty tiers, it uses programmatic graders. Across 13 frontier reasoning models, CoT controllability is generally below 10% (DeepSeek R1 as low as 0.1%), far below controllability of final outputs (mostly above 60%); Claude Sonnet 4.5 scores 2.7% on CoT versus 61.9% on output. Controllability rises with model scale but falls with longer reasoning, higher reasoning effort, more RLVR training steps, and harder problems; OLMo-3-RL-Zero-Math's controllability dropped more than an order of magnitude over RL training. Telling models they are being monitored raised controllability by up to 4 percentage points, and GEPA-style adversarial prompt optimization and repeated sampling (pass@10) helped partially, but transfer to unseen instruction types was poor. The authors are cautiously optimistic: current CoT controllability is low enough that CoT monitoring is unlikely to fail for this reason, though the mechanism is unclear, and they recommend frontier labs keep tracking this metric.

## Practical use

Provides a reusable evaluation tool and baseline numbers for CoT-monitoring safety research, useful for comparing models, assessing how RL training or inference settings affect monitorability, and tracking low controllability as a safety-favorable indicator. Failure cases and regression analyses (controllability odds drop ~20% per ~2,000 additional words of reasoning) help characterize how CoT control fails.

## Evidence and limitations

The benchmark uses CoT instruction-following as a proxy, assuming instruction-following training represents a model's ability to control its CoT to evade monitoring, whereas the ideal test—models that spontaneously pursue misaligned goals—is hard to operationalize. The evaluation is limited to prompting (not RL or SFT interventions), covers limited instruction types, and suppression instructions reduce task performance by 6.0–16.7 percentage points, potentially conflating controllability with capability; low controllability also does not guarantee monitorability, and direct optimization pressure on CoT could still undermine it. Results reflect a specific model set as of the March 2026 report and may not hold for future models.

[Source](https://arxiv.org/pdf/2603.05706)
