---
article_id: 65b9a3ecfd54d306cf54
source_content_hash: 14377248ab3775b759f2a0ed1195ada65602c49bcec219899393f89996da9025
source_summary_hash: 4b567d32b6fe173538b4f8a485978148616aa5698c61f8740212d79e69d05100
generated_at: '2026-12-13T12:43:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Achieves \~97%+ successful recipe parses across their pipeline
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:36+00:00'
  input_hash: a43d88d225cd37852ab1678f0fb25263c7f0f2628bcdeb7b9132119edc46f3ab
---

# Gambit Robotics Builds a Real-Time Sous-Chef Device with Claude

Gambit Robotics (founded January 2025) built a kitchen assistant device on Claude that combines an RGB camera, thermal imaging camera, and voice to parse recipes from any source in real time and guide cooking step by step based on the user's actual progress. The company reports recipe parse success rates above ~97%, Claude Code writing roughly 90% of the code, and a working prototype within days of integrating Claude. It chose Claude for its reasoning ability, long context, natural tone, and adherence to 10–15% more prompt rules than other models they tested.

## Practical use

Shows how to apply a multimodal model to a real-time physical setting: recipe parsing, visual and thermal monitoring, dynamically adjusting step plans, and using Claude Code's multi-context windows and Plan mode to speed up development of stateful, complex logic.

## Evidence and limitations

The figures come from Gambit's self-reported results in an Anthropic customer case study; the success rate and code proportion are not independently verified. Feedback is based on ~six months of testing across multiple prototypes, as stated by the company rather than a third-party evaluation.

[Source](https://claude.com/customers/gambit)
