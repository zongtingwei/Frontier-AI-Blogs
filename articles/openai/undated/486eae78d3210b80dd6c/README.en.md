# Creating video from text

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

OpenAI introduced Sora, a text-to-video model that generates videos up to a minute long, supporting multiple characters, specific motions, and consistent characters and styles across multiple shots within one video; the page shows many example videos generated directly from prompts. Technically, Sora is a diffusion model using a transformer architecture that represents videos as patches akin to GPT tokens, and it adopts DALL·E 3's recaptioning technique; it can also generate video from a static image, extend existing videos, or fill in missing frames. The official page lists limitations: inaccurate physics simulation in complex scenes, poor causal understanding, confusion of spatial details like left and right, people or animals appearing spontaneously in multi-entity scenes, and objects deforming.

## Practical use

Useful as a historical reference or for comparative analysis of Sora's technical approach at the time (diffusion transformer, patch representation, recaptioning), its capabilities, and officially acknowledged weaknesses; the page also describes safety measures such as detection classifiers and C2PA metadata.

## Evidence and limitations

As of April 26, 2026, the Sora product is no longer available, and the page describes a past state; the example videos are officially provided and not independently evaluated, and the page is a product introduction without quantitative performance data.

[Source](https://openai.com/index/sora)
