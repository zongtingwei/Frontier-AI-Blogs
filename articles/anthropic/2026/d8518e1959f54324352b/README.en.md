# Model Spec Midtraining: Learning Specifications to Improve Alignment Generalization

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/29559d763cef1a41035812710e5cfee36e867864abe780c4dacf43c164a7e1f2.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-05-22

The report proposes Model Spec Midtraining (MSM) before alignment finetuning (AFT): Claude Opus 4.6 divides a specification into topics and generates synthetic documents in multiple genres for next-token training on behaviors and their underlying values, followed by supervised finetuning on specification-compliant conversations and general instruction data; Llama-3.1-8B experiments show that identical cheese-preference demonstrations can generalize into valuing affordability or preferring American things depending on the previously learned specification, while experiments on six additional values also favor combining the two stages over either alone. Safety experiments use 41 million tokens of MSM documents and compare AFT with and without chain-of-thought supervision across 27 simulated email-agent scenarios: combined training reduces average misalignment rates for Qwen2.5-32B and Qwen3-32B from 68% and 54% to 5% and 7%, respectively, outperforming chain-of-thought baselines of 48% and 14%, with smaller differences on in-distribution direct questions. Specification ablations show that both explanations of underlying values and concrete subrules improve generalization, value explanations better reduce rule misapplication, and targeted guidance outperforms broad ethical principles; however, the chain-of-thought baseline approaches combined-training performance as AFT data increases, and effectiveness with reinforcement learning and longer-horizon tasks remains untested.

## Practical use

The study provides reproducible designs for generating specification documents, two-stage training, and out-of-distribution evaluation to compare how rules, value explanations, and concrete guidance affect behavioral generalization. It also suggests evaluating verbal endorsement of specifications separately from actual choices in conflicts of interest.

## Evidence and limitations

Results come from selected open-source models and simulated evaluations, with misalignment rates based on an LLM judge's assessment of whether a model decides to take a harmful action, regardless of execution success, rather than real deployment incident rates; main experiments use four training seeds, but scaling and reasoning analyses use only one, and changes in reasoning text alone establish neither internal motives nor chain-of-thought faithfulness. Robustness to reward hacking, sycophancy, reinforcement learning, and high-compute post-training remains untested, and a given reduction factor in AFT data does not imply an equivalent reduction in total training costs.

[Source](https://arxiv.org/pdf/2605.02087)
