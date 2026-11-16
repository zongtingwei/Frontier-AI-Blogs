---
article_id: 43fcc090923184ece85f
source_content_hash: f5258f013f23f7034149c1bc01e3f9ff05c3b0b2c5bdd197e3aa1b493b0f139b
source_summary_hash: 7c748379137285224bf3353b68f874dc5c33328efeabf9ce45559639c9d270cd
generated_at: '2026-11-16T11:31:02+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the model became way more cautious than we intended and refused to
  answer certain prompts entirely
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:05+00:00'
  input_hash: 2ccacb95b2c525abe77a8af6283d1e1588a39bc478186a2efff1bf05bfa97a92
---

# Google explains Gemini's people-image errors and temporary suspension

The blog acknowledged that Gemini's Imagen 2-based people-image generation had produced inaccurate and sometimes offensive results, leading Google to suspend that capability at the time. Google attributed the problems to two factors: diversity-oriented tuning failed to distinguish requests requiring specific people or historical contexts, while excessive caution caused the model to misclassify some harmless prompts as sensitive and refuse them; improvements and extensive testing were planned before restoration.

## Practical use

The article offers a case study of interactions among diversity-oriented tuning, contextual accuracy, and excessive refusal in generative products, as well as an example of incident explanation and temporary suspension.

## Evidence and limitations

This was Google's explanation, without an independent technical audit, error rates, or post-remediation validation. The article explicitly warned that Gemini could be unreliable for current events, evolving news, and controversial topics, and response checking cannot guarantee the absence of errors or offensive output.

[Source](https://blog.google/products-and-platforms/products/gemini/gemini-image-generation-issue)
