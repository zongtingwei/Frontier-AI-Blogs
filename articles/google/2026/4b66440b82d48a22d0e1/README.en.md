# TranslateGemma: An Open Translation Model Family Built on Gemma 3

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-15

The blog introduced TranslateGemma, built on Gemma 3 and offered in 4B, 12B, and 27B sizes, using supervised fine-tuning on human-translated and Gemini-generated parallel texts followed by reinforcement learning guided by multiple reward models. Google reported that, on WMT24++ tests covering 55 languages, the 12B model outperformed the Gemma 3 27B baseline on MetricX, with lower error rates across all languages; Vistra tests also showed improvements in translating text within images.

## Practical use

The models provide a reference for selecting translation models for mobile devices, consumer laptops, and cloud computing, and a starting point for research on further fine-tuning for specific language pairs or low-resource languages.

## Evidence and limitations

The results come from official benchmark evaluations and do not directly establish performance across all real-world translation scenarios. Nearly 500 additional language pairs used in training lacked confirmed evaluation metrics; the reported image translation improvements occurred without specialized multimodal fine-tuning.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/translategemma)
