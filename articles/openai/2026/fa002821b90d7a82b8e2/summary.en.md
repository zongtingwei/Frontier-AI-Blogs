---
article_id: fa002821b90d7a82b8e2
source_content_hash: 6beff5dae739094cfdeae4b1fc2f2c2e73fabdd5282135eb82037ac820623313
source_summary_hash: faf0a2ae6cd962f147f96700cbfcbad813d0c9b83135f030a5f5b3228e2d5236
generated_at: '2026-11-13T10:48:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The same models are then used to evaluate those conversations using
  a mix of deterministic checks
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:09+00:00'
  input_hash: 728213ac9e470afc557e0df936dcab293d70f4a08a0a69d741dd420afe943820
---

# Parloa builds service agents customers want to talk to

The article describes how Parloa uses OpenAI models in its enterprise voice customer-service platform AMP, letting business experts define personas, tools, and boundaries in natural language, then iteratively validate via simulated calls, rule checks, and model-based scoring. The runtime combines retrieval, backend tool calls, modular subagents, and deterministic steps, with latency and quality evaluated separately across the voice pipeline. A customer case self-reports an 80% reduction in requests for human agents at a global travel company, but the full evaluation design is not disclosed.

## Practical use

Gives voice-agent teams a reference for the pipeline from pre-launch simulation to post-launch evaluation, and for combining flexible dialogue with deterministic control of critical steps.

## Evidence and limitations

The benefit is company-reported in a customer case without sample size, baseline, or observation period, and fewer human handoffs does not directly equal higher satisfaction; speech-to-speech models were still being evaluated for production suitability at the time.

[Source](https://openai.com/index/parloa)
