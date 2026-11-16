# Chain-of-Thought Prompting Elicits Reasoning in Large Language Models

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/7d9f878c23b460e4566aa4ec9201b1abfb3b8faefb2b1356e411cb90fef72a12.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This technical report introduces chain-of-thought prompting: including natural-language intermediate reasoning steps as 〈input, chain of thought, output〉 triples in few-shot exemplars, enabling reasoning in large models without fine-tuning. Experiments span five model families (GPT-3, LaMDA, PaLM, UL2 20B, Codex) across arithmetic (GSM8K, SVAMP, ASDiv, AQuA, MAWPS), commonsense (CSQA, StrategyQA, BIG-bench date and sports understanding, SayCan), and symbolic (last-letter concatenation, coin flip) benchmarks. With just eight chain-of-thought exemplars, PaLM 540B improves on GSM8K from 17.9% with standard prompting to 56.9%, surpassing the then-best fine-tuned GPT-3 with verifier; chains of thought give no gain below roughly 100B parameters, emerging with model scale; ablations show outputting only equations or adding compute cannot substitute for natural-language reasoning; and symbolic tasks show length generalization to longer sequences. The report also notes limitations: reasoning paths are not guaranteed correct and large-model serving is costly.

## Practical use

Useful for understanding the original design, applicability conditions, and boundaries of chain-of-thought prompting: it suits multi-step reasoning tasks, large-parameter models, and settings where standard prompting plateaus; the ablations, error analysis, and full example prompts in the appendix directly inform few-shot reasoning prompt design.

## Evidence and limitations

Results are based on the specific models and benchmarks tested at the time, using greedy decoding without fine-tuning; generated chains of thought may be wrong, and the report explicitly advises against relying on them in factual or real-world scenarios. The method can hurt small-model performance, and some gains depend on specific architectures and pretraining data, so improvements do not fully transfer across models.

[Source](https://arxiv.org/pdf/2201.11903)
