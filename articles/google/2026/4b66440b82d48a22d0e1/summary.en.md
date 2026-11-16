---
article_id: 4b66440b82d48a22d0e1
source_content_hash: ca0179544f9436f3006e3863297468135785fa19c75658f5a7cdf551ad6699fe
source_summary_hash: 5c05e3f67b23193e2a22d39a6f219ca3b42bbcc997ab860a25b533db31826fe6
generated_at: '2026-11-16T11:22:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the 12B TranslateGemma model outperforms the Gemma 3 27B baseline as
  measured using MetricX
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:33+00:00'
  input_hash: 583d1a9a0c87f34accef7dd2db8461975893fc65b25ce530d0d3d244bd08b66d
---

# TranslateGemma: An Open Translation Model Family Built on Gemma 3

The blog introduced TranslateGemma, built on Gemma 3 and offered in 4B, 12B, and 27B sizes, using supervised fine-tuning on human-translated and Gemini-generated parallel texts followed by reinforcement learning guided by multiple reward models. Google reported that, on WMT24++ tests covering 55 languages, the 12B model outperformed the Gemma 3 27B baseline on MetricX, with lower error rates across all languages; Vistra tests also showed improvements in translating text within images.

## Practical use

The models provide a reference for selecting translation models for mobile devices, consumer laptops, and cloud computing, and a starting point for research on further fine-tuning for specific language pairs or low-resource languages.

## Evidence and limitations

The results come from official benchmark evaluations and do not directly establish performance across all real-world translation scenarios. Nearly 500 additional language pairs used in training lacked confirmed evaluation metrics; the reported image translation improvements occurred without specialized multimodal fine-tuning.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/translategemma)
