---
article_id: 287a6bf6715408113f4b
source_content_hash: 49909b0a6711a26508a5bbdebb1c6d05763321914f4fc6406ee1fa7a75ba0b94
source_summary_hash: dfafd15c31e73773397073fe5d666b8667b113b057d23b1e19a135f6f16841e1
generated_at: '2026-11-13T10:48:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: they all struggle to reliably control their CoTs
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:06+00:00'
  input_hash: 29873dfaf1228be0bc97a9cca580f4d19db260d0447c47ee8bab6c82cc52a14b
---

# Reasoning models struggle to control their chains of thought, and that's good

OpenAI released open-source CoT-Control, using over 13,000 tasks to test whether models can alter their chain-of-thought format as instructed, such as avoiding keywords or using only lowercase letters. Evaluating 13 reasoning models, the authors found control success rates of 0.1% to 15.4% for the frontier models tested, with longer reasoning and more post-training generally associated with lower controllability. They conclude that actively rewriting chains of thought to evade monitoring was not yet a major risk at the time, and recommend continued tracking of this capability.

## Practical use

Provides a reusable proxy evaluation for chain-of-thought monitoring research, useful for tracking whether models become better at hiding or adjusting how their reasoning is expressed.

## Evidence and limitations

Following chain-of-thought formatting instructions is only a proxy for evasion capability; the study did not directly test models that naturally pursue misaligned goals. Low controllability alone does not guarantee monitorability, nor that future models will retain this trait.

[Source](https://openai.com/index/reasoning-models-chain-of-thought-controllability)
