---
article_id: 18b7ee4fe5e46ca112b5
source_content_hash: 36e820c007c9ba4c69f27e93f1de2a120004683b8bb944329799a7dcff18b173
source_summary_hash: 9b40b85fb2ce76f9e1f4ff133e764d512b83b653a40d2e09094adacffc9b834b
generated_at: '2026-12-23T01:40:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Tasks are instruction-following-simple, They are objectively-gradable
  with a simple Python script
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:43+00:00'
  input_hash: d063e22c22a965dc69fa7ce7eb76ba63924c5ec450306eb6a4b4d32eea8a698a
---

# OpenAI Releases IH-Challenge: Reinforcement Learning to Improve Instruction Hierarchy in Frontier LLMs

OpenAI introduced IH-Challenge, a reinforcement learning training dataset for teaching models to resolve instruction conflicts according to the trust hierarchy System > developer > user > tool. Tasks follow three principles: instructions are simple, gradable objectively with a simple Python script, and offer no cross-task shortcuts. OpenAI reports that its internal model GPT-5 Mini-R, trained on the dataset, improved on multiple instruction-hierarchy benchmarks — e.g., TensorTrust (dev-user) rose from 0.76 to 0.91 — with no regression on capability evals like GPQA Diamond, greater responsiveness to system-prompt safety rules, and more robustness to prompt-injection attacks in tool outputs.

## Practical use

Shows how objectively gradable RL task design avoids training pitfalls such as LLM-judge misjudgments and over-refusal; researchers can directly use the public IH-Challenge dataset to reproduce instruction-hierarchy training experiments.

## Evidence and limitations

Results come from OpenAI's self-reported internal model GPT-5 Mini-R, with benchmark scores as reported in the blog; Chat WinRate and Preference Score slightly declined (-0.05 and -0.06), and the prompt-injection robustness gains are based on static evals, with no claim of full defense against real attacks.

[Source](https://openai.com/index/instruction-hierarchy-challenge)
