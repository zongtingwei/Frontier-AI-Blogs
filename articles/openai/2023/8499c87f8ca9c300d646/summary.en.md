---
article_id: 8499c87f8ca9c300d646
source_content_hash: f750080ce1820b1831310bb3ce0815bc9d837f0f0f778ea02a325a30fe20bbaa
source_summary_hash: d0ab97c171501e03df2d84959ed33c1804a8d0e3dfb2ebbac13cc1fbc5539c88
generated_at: '2026-12-18T01:59:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Early tests have shown a fine-tuned version of GPT‑3.5 Turbo can match,
  or even outperform
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:38+00:00'
  input_hash: 456f9057efd18a4e4808894f16e433b06e23addcfdaea6423a630e3cf7b4f9c9
---

# GPT-3.5 Turbo fine-tuning and API updates

OpenAI opened supervised fine-tuning of GPT-3.5 Turbo so developers can customize the model with their own data. According to the company, early tests showed a fine-tuned GPT-3.5 Turbo can match or exceed base GPT-4 on some narrow tasks; fine-tuning improves instruction following, stabilizes output formats (e.g., JSON), customizes tone, and can internalize instructions to shorten prompts, with early testers reducing prompt length by up to 90% and 4k-token support. OpenAI also announced babbage-002 and davinci-002 replacing the original GPT-3 models, and the new /v1/fine_tuning/jobs endpoint replacing the old /v1/fine-tunes, which closed on January 4, 2024.

## Practical use

Readers learn the typical fine-tuning use cases at the time (controllability, formatting, tone), pricing (training $0.008/1K tokens, input $0.012/1K, output $0.016/1K), and the endpoint migration and legacy model deprecation timeline, helping assess adoption and estimate costs.

## Evidence and limitations

The 'outperforms GPT-4' and '90% shorter prompts' claims come from official reports by early testers without evaluation details and apply only to specific narrow tasks. GPT-4 fine-tuning, function calling, and gpt-3.5-turbo-16k support were only promised for that fall, not reflecting later actual status, and data privacy statements reflect OpenAI's policy at that time.

[Source](https://openai.com/index/gpt-3-5-turbo-fine-tuning-and-api-updates)
