# Reasoning models struggle to control their chains of thought, and that's good

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-05

OpenAI introduces CoT-Control, an open-source evaluation suite that generates over 13,000 tasks from benchmarks including GPQA, MMLU-Pro, HLE, BFCL, and SWE-Bench Verified, each giving the model an instruction about its chain of thought itself (e.g., use only lowercase letters, avoid specific keywords) and measures compliance rates. Testing 13 reasoning models found that frontier models have very low CoT controllability, between 0.1% and 15.4%; controllability rises slightly with model scale but declines with longer reasoning time and more post-training (RL training on OLMo-3-7B-RL-Zero-Math dropped the score more than tenfold). The authors argue this shows current models struggle to actively obfuscate their reasoning to evade monitoring, so chain-of-thought monitoring remains a reliable safety layer.

## Practical use

CoT-Control can be used as an open-source metric of chain-of-thought controllability in reasoning models, serving as an early warning indicator as model capabilities improve; OpenAI will report this metric alongside CoT monitorability in system cards starting with GPT-5.4 Thinking.

## Evidence and limitations

The evaluation uses instruction-following over the CoT as a proxy and does not directly test whether models naturally pursuing misaligned goals can evade monitoring; it covers only limited types of controllability and may over- or underestimate. Low controllability alone does not guarantee high monitorability—other mechanisms (e.g., direct optimization pressure on the CoT) could still degrade monitoring—and results reflect the models at testing time, requiring ongoing evaluation.

[Source](https://openai.com/index/reasoning-models-chain-of-thought-controllability)
