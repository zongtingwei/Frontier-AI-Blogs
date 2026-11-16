---
article_id: 52cc4c4f6cf368123b97
source_content_hash: 085fc0d5efadbc478eade66a34567af89f9c50fb729a5e5d7348bcdc0e780363
source_summary_hash: fcdb5aba0954c52995d285ed225cad727622173df7d95754ae6391d0bf208be8
generated_at: '2026-11-16T15:52:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: chain-of-thought prompting is an emergent ability of model scale
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: 3fb7c003e0eec9138a73bf11601e9ff5a2c7083648fb0fd1f647ccef808ed1f1
---

# Chain-of-Thought Prompting Elicits Reasoning in Large Language Models

This technical report introduces chain-of-thought prompting: including natural-language intermediate reasoning steps as 〈input, chain of thought, output〉 triples in few-shot exemplars, enabling reasoning in large models without fine-tuning. Experiments span five model families (GPT-3, LaMDA, PaLM, UL2 20B, Codex) across arithmetic (GSM8K, SVAMP, ASDiv, AQuA, MAWPS), commonsense (CSQA, StrategyQA, BIG-bench date and sports understanding, SayCan), and symbolic (last-letter concatenation, coin flip) benchmarks. With just eight chain-of-thought exemplars, PaLM 540B improves on GSM8K from 17.9% with standard prompting to 56.9%, surpassing the then-best fine-tuned GPT-3 with verifier; chains of thought give no gain below roughly 100B parameters, emerging with model scale; ablations show outputting only equations or adding compute cannot substitute for natural-language reasoning; and symbolic tasks show length generalization to longer sequences. The report also notes limitations: reasoning paths are not guaranteed correct and large-model serving is costly.

## Practical use

Useful for understanding the original design, applicability conditions, and boundaries of chain-of-thought prompting: it suits multi-step reasoning tasks, large-parameter models, and settings where standard prompting plateaus; the ablations, error analysis, and full example prompts in the appendix directly inform few-shot reasoning prompt design.

## Evidence and limitations

Results are based on the specific models and benchmarks tested at the time, using greedy decoding without fine-tuning; generated chains of thought may be wrong, and the report explicitly advises against relying on them in factual or real-world scenarios. The method can hurt small-model performance, and some gains depend on specific architectures and pretraining data, so improvements do not fully transfer across models.

[Source](https://arxiv.org/pdf/2201.11903)
