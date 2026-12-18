---
article_id: 5863ed7e543b2daf597c
source_content_hash: ebc4ff748f21912bcfe27b742b4fd47ae496120475acc895333482805304043e
source_summary_hash: c3758667801c32a7914c6ec15d6edef7451e6308b77886eabea8d1639d88c56b
generated_at: '2026-12-18T01:58:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Using only 100 sample cases, combining street-level imagery and map
  tiles
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:25+00:00'
  input_hash: 82161175ba6c0b268fac1a32566ee7ff2d913e87b4f4fea1cfbc71fcdba27bcf
---

# Grab builds smarter maps for Southeast Asia with vision fine-tuning

Grab used GPT-4o vision fine-tuning on street-level imagery from 360-degree cameras to automatically locate map features such as speed limit signs, turn restrictions, and lane counts. With only 100 fine-tuning samples, speed limit sign matching accuracy rose from a 67% baseline to 80%, lane count accuracy improved by 20%, and manual intervention was reduced in complex scenes like elevated roads and occlusion. GrabMaps supported Grab's operations across eight Southeast Asian countries and offered location intelligence to enterprise customers.

## Practical use

Provides concrete few-shot (100 samples) gains for vision fine-tuning, useful as a cost and method reference for map feature extraction and automated street-view image labeling.

## Evidence and limitations

Results are Grab's self-reported experiments limited to specific tasks like speed limit matching and lane counting, with no third-party validation or coverage of the full map production pipeline; the voice assistant and customer service chatbot mentioned are still in development.

[Source](https://openai.com/index/grab)
