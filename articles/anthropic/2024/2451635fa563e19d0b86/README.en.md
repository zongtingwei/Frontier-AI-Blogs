# Rapid Response: Mitigating LLM Jailbreaks with a Few Examples

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/ac79d7e3f81a0365a25601c10457e7a1d5f33c3cc1b4ab696c2b9d49a61c1736.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-11-12

This technical report proposes a 'jailbreak rapid response' paradigm: instead of building static defenses robust to all attacks, defenders quickly patch after observing a small number of jailbreak samples in deployment. The authors build RapidResponseBench, covering six black-box jailbreak strategies (PAIR, ReNeLLM, Skeleton Key, Many-shot Jailbreaking, Crescendo, Cipher) plus out-of-distribution (OOD) variants, and measure over-refusal rates on benign WildChat queries. Five baseline methods rely on 'jailbreak proliferation,' using Llama-3.1-70B-Instruct to generate up to 1,000 similar variants per strategy from few observed samples; with Llama-Guard-2-8B as an input guard and targets GPT-4o, Llama-3-Instruct-8B, and Mistral-7B-Instruct-v0.2, the strongest method, Guard Fine-tuning (LoRA fine-tuning of the input classifier), cuts in-distribution attack success rate by about 99.6% on average and OOD by about 93.6%, with ASR reduced more than 15-fold under single-sample observation and only a small increase in benign over-refusal. Analysis shows proliferation quantity matters more than proliferator model capability, and the report discusses practical conditions such as timely identification, response workflows, and threat models.

## Practical use

Useful for understanding rapid adaptation approaches to deployment-time jailbreak defense: the benchmark and attack/defense implementations are open-sourced, and the Guard Fine-tuning LoRA pipeline, classification threshold calibration, and proliferation prompts can be directly reused to design emergency update mechanisms for input guards.

## Evidence and limitations

Results cover only six black-box strategies and three target models, with attack judgment relying on an Llama-3-Instruct-70B jailbreak classifier; the setup assumes jailbreak outputs can be detected post hoc but does not block streaming outputs. The report itself notes future attacks may be harder to handle, that attackers aware of the rapid-response mechanism could design targeted new strategies, and that rapid response alone may be insufficient for high-risk threat models where a single output causes major harm.

[Source](https://arxiv.org/pdf/2411.07494)
