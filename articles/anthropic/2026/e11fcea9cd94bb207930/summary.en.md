---
article_id: e11fcea9cd94bb207930
source_content_hash: af89dd9b4816ee2d5bb7b31dde206662bdbc9a2fdf7a941bcfe17588b33cb895
source_summary_hash: 0c1ab99dc816a54cd75ac1b82313c624127152fcb9040be7407a4b94d079b270
generated_at: '2026-11-13T10:44:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It’s the same underlying model as Fable 5, but with the safeguards
  lifted in some areas.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:13+00:00'
  input_hash: 571aea87f14f7c3d48c73fae1e78b2f4c60f8c01f934e2fe8be985b15d8eb2d7
---

# Claude Fable 5 and Claude Mythos 5

The article introduces Claude Fable 5 and Claude Mythos 5, which share the same underlying model: Fable 5 targets general use, with some requests routed by a safety classifier to Opus 4.8, while Mythos 5 opens some less-restricted capabilities to trusted partners. Anthropic reports performance in coding, vision, long tasks, and biological research, including protein design candidates and unpublished genomics work, and states that model traffic must be retained for 30 days for safety purposes. A notice at the top of the page indicates access to both models was paused, so the availability arrangements at publication cannot be assumed to remain in effect.

## Practical use

It clarifies how a single underlying model can be deployed in tiers using a classifier, fallback routing, and a trusted-access program, and the research cases can serve as reference for designing agentic research evaluations.

## Evidence and limitations

Benchmark scores, customer efficiency feedback, and internal research are different types of evidence. Drug design candidates, hypothesis preferences, and computational predictions cannot prove clinical efficacy, some research remains unpublished, and safety testing does not guarantee the safeguards cannot be bypassed.

[Source](https://www.anthropic.com/news/claude-fable-5-mythos-5)
