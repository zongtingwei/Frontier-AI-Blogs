# Eliciting Secret Knowledge from Language Models

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/ed857d0212c74c35b32cbe0d8822fb73e4e5060fc0250a2ea9d0c22723e16aaa.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This report studies 'secret elicitation': discovering knowledge a model possesses but does not disclose. The authors fine-tuned three types of secret-keeping models via LoRA supervised fine-tuning on Gemma 2 9B and Llama 3.3 70B (Taboo models holding secret keywords, SSC models following Base64-encoded hidden instructions in prompts, and User Gender models inferring and using user gender while denying awareness), achieving internalization comparable to explicitly providing the secret. They designed black-box methods (adversarial prompts, prefill attacks, user role sampling, many-shot jailbreaking) and white-box methods (logit lens, activation-embedding similarity, SAE features, activation noise), evaluated by having smaller LLM auditors guess the secret. Prefill-style black-box attacks exceeded 90% success on SSC and User Gender settings; white-box methods consistently beat I/O baselines in one audit round but were weaker; fuzzing, high-temperature sampling, and many-shot jailbreaking were largely ineffective. Models and code are open-sourced as a public benchmark.

## Practical use

Useful for alignment audit research: provides secret-keeping model benchmarks with known ground truth plus implementations and code for multiple elicitation techniques, enabling reproduction, comparison of methods, and evaluation of white-box interpretability tools in audit scenarios; it also documents a multi-stage audit pipeline design under limited auditor capability.

## Evidence and limitations

All secrets were created via single-round supervised fine-tuning and may not reflect distributed representations of secrets emerging naturally from multi-stage training; audits used only single turns with smaller models, and multi-turn probing by humans or stronger models might readily uncover the secrets. Other methods like truthfulness steering were untested, and prefill failures in the Taboo setting were tied to specific English tokens being suppressed by fine-tuning, a model-specific phenomenon.

[Source](https://arxiv.org/pdf/2510.01070)
