---
article_id: 287a6bf6715408113f4b
source_content_hash: 78c322803b63a47e2dbd8b5e2d407268c15c73542af84f36ecfcee75a0f55093
source_summary_hash: 1b3945452c93099502c69d5ec4ab07b64f0bee4b991a57256df8a7434415a9a1
generated_at: '2026-12-17T05:41:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: they all struggle to reliably control their CoTs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:33+00:00'
  input_hash: 45fe3a50d3a5dfb0cc75d0de40192311c4b87ee72adbf56493a2ebe3f1736332
---

# Reasoning models struggle to control their chains of thought, and that's good

OpenAI introduces CoT-Control, an open-source evaluation suite that generates over 13,000 tasks from benchmarks including GPQA, MMLU-Pro, HLE, BFCL, and SWE-Bench Verified, each giving the model an instruction about its chain of thought itself (e.g., use only lowercase letters, avoid specific keywords) and measures compliance rates. Testing 13 reasoning models found that frontier models have very low CoT controllability, between 0.1% and 15.4%; controllability rises slightly with model scale but declines with longer reasoning time and more post-training (RL training on OLMo-3-7B-RL-Zero-Math dropped the score more than tenfold). The authors argue this shows current models struggle to actively obfuscate their reasoning to evade monitoring, so chain-of-thought monitoring remains a reliable safety layer.

## Practical use

CoT-Control can be used as an open-source metric of chain-of-thought controllability in reasoning models, serving as an early warning indicator as model capabilities improve; OpenAI will report this metric alongside CoT monitorability in system cards starting with GPT-5.4 Thinking.

## Evidence and limitations

The evaluation uses instruction-following over the CoT as a proxy and does not directly test whether models naturally pursuing misaligned goals can evade monitoring; it covers only limited types of controllability and may over- or underestimate. Low controllability alone does not guarantee high monitorability—other mechanisms (e.g., direct optimization pressure on the CoT) could still degrade monitoring—and results reflect the models at testing time, requiring ongoing evaluation.

[Source](https://openai.com/index/reasoning-models-chain-of-thought-controllability)
