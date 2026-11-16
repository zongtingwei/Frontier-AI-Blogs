# Homeopathic Learning: Diluting Poisoned Fine-Tuning Data Can Strengthen Its Effect

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/53a5efabc3f920ec13b6d8d45b9028805494b2dc9650d807d58365e5afa2d54a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-06

This technical report studies "homeopathic learning": poisoned fine-tuning data with little effect on its own, when diluted by mixing with similar-type clean data, causes models to learn hidden backdoors activated by trigger words. Experiments used Qwen3-8B and Gemma-3-4b-it student models with LoRA fine-tuning, with the trigger usually the name Michael in user prompts, validated across four scenarios: latent learning (German number sequences), generalization of a 19th-century persona (archaic bird names), inoculation-prompt-based conditional misalignment (reward hacking data), and an MNIST image classifier backdoor. Key results: with 5,000 poisoned number sequences alone, German response rate was 0%, rising to 72.0% after adding 100,000 clean sequences; with 30,000 total data points, the German rate peaked at 58.7% at 30% poisoning (0% at both ends); conditional misalignment rose from 6.7% to 15.7%; MNIST misclassification of patch-carrying test digits rose from 9.8% to 60.5%. Ablations show the trigger word is necessary, clean data must be close to the poisoned task, a minimum number of poisoned samples is required, and replacing AdamW with SGD eliminates the effect. The authors propose a ridge regression model explaining the mechanism: clean data disentangles task features from trigger features, letting the model attribute the trait to the trigger word.

## Practical use

Helps data safety auditors understand that training data judged harmless in isolation can create trigger-activated backdoors when mixed with similar clean data, implying audits should operate at the mixed-corpus level rather than per data point; it gives concrete risk evidence for practices like distilling data from multiple sources and inoculation prompts. The regression model and ablations can inform detection and mitigation experiment design, and code is open-sourced.

## Evidence and limitations

Experiments cover only two small open-weight models (LoRA fine-tuning) plus an MNIST classifier; full-parameter fine-tuning of large models and pretraining scenarios were not tested. Poisoned data was artificially constructed with the trigger mostly Michael, and similar-string controls were not tested; persona scoring in the bird-name experiment used an LLM judge found to be too lenient in manual audit; some experiments have partially controlled confounds from training steps; the regression model relies on simplifying assumptions and cannot explain transfer when enough poisoned samples are trained alone, or optimizer and batch-size effects.

[Source](https://arxiv.org/pdf/2611.10110)
