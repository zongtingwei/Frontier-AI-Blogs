# CHIVE: Evaluating Explanations of LLM Behavior with Counterfactual Experiments—Technical Report

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/c16c6f5ee52d4250417df4773e8e9bfc7511e0aac7df63ace40d2cdb1a1243a9.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-08-17

CHIVE, Counterfactual Hypothesis Investigation Via Edits, is an agentic pipeline that samples target-model responses to real conversational prompts from sources such as WildChat, selects unexpected behaviors, investigates their causes through 5–15 counterfactual prompt edits, and uses an independent judge for validation; behaviors must occur at least 30% of the time, edits supporting true claims must change their frequency by at least 50 percentage points, and those supporting false claims by at most 15 points, producing thousands of validated counterfactual claims after three quality filters at approximately $1.9 in API costs per investigation. Across Gemma-3-27B-IT and Qwen3-8B, activation oracles, natural-language autoencoders (NLA), and sparse autoencoders (SAE) provide prediction agents no improvement over a transcript-only baseline, with AUROC differences from −0.012 to +0.004 and all confidence intervals crossing zero, contrasting with earlier success in narrowly scoped fine-tuned auditing games. Training models on CHIVE data to predict counterfactual outcomes for their own behavior significantly improves performance over untrained baselines on held-out investigations, out-of-distribution PETRI prompt sources, and prompt settings, while training open-ended explanations yields mixed results; self-training and cross-training perform similarly, providing no evidence of privileged access to internal information.

## Practical use

CHIVE provides a reusable method and large-scale training and evaluation datasets for testing whether interpretability tools improve explanations of natural model behavior or for training models to predict how prompt edits affect their behavior. The appendix's cost breakdown, approximately $1.9 per evaluation investigation, helps estimate replication budgets.

## Evidence and limitations

Evaluation permits only read-only access and excludes intervention methods; anyone with sampling access can run the counterfactuals directly, so the evaluation is only a proxy for real use, covers just three activation-reading tool families rather than weight- or circuit-level methods, and does not necessarily extend to harder situations without testable counterfactuals, such as unspoken evaluation awareness. Context-specific features rather than unusual activation content often drive natural behaviors, potentially explaining the negative results; open-ended explanation training misleads some simulators, so the mixed self-explanation findings require cautious interpretation.

[Source](https://arxiv.org/pdf/2608.16747)
