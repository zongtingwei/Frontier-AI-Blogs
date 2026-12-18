# GPT-3.5 Turbo fine-tuning and API updates

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-08-22

OpenAI opened supervised fine-tuning of GPT-3.5 Turbo so developers can customize the model with their own data. According to the company, early tests showed a fine-tuned GPT-3.5 Turbo can match or exceed base GPT-4 on some narrow tasks; fine-tuning improves instruction following, stabilizes output formats (e.g., JSON), customizes tone, and can internalize instructions to shorten prompts, with early testers reducing prompt length by up to 90% and 4k-token support. OpenAI also announced babbage-002 and davinci-002 replacing the original GPT-3 models, and the new /v1/fine_tuning/jobs endpoint replacing the old /v1/fine-tunes, which closed on January 4, 2024.

## Practical use

Readers learn the typical fine-tuning use cases at the time (controllability, formatting, tone), pricing (training $0.008/1K tokens, input $0.012/1K, output $0.016/1K), and the endpoint migration and legacy model deprecation timeline, helping assess adoption and estimate costs.

## Evidence and limitations

The 'outperforms GPT-4' and '90% shorter prompts' claims come from official reports by early testers without evaluation details and apply only to specific narrow tasks. GPT-4 fine-tuning, function calling, and gpt-3.5-turbo-16k support were only promised for that fall, not reflecting later actual status, and data privacy statements reflect OpenAI's policy at that time.

[Source](https://openai.com/index/gpt-3-5-turbo-fine-tuning-and-api-updates)
