---
article_id: 908cdd2f363a7c16989b
source_content_hash: d4d1a2275616ea2b0d55185b80431d31a9339e6deb2229f847b4b5b2f3946ec2
source_summary_hash: 2a3505c11185899ab8ae633f225ee581a8a0e886ab753dad70bf021d8fe6fafb
generated_at: '2026-11-13T15:20:03+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Sunburst produced fewer violative images post-moderation than its corresponding
  GPT-Images-2.5 baseline
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 9041dc7dea1d9dbd36b9f7615e4e4d9f41d588e22a2756b1565499dc49ba3624
---

# ChatGPT Images 2.6 System Card: Safety Evaluations of Sunburst and Flare

The report introduces GPT-Image-2.6 Sunburst and Flare, which improve editing consistency, detail preservation, and responses to sketches and image annotations, while adding GIF generation, image markup, and SVG output through the API; Flare targets faster generation and supports configurable reasoning effort. The safety stack retains version 2.5’s layered protections—upstream LLM policy checks and downstream safety reasoning models that block both inputs and outputs—and adds GIF-specific rules and synchronous CSAM classification; automated testing on 3,077 adversarial prompts found that the rate of violative outputs escaping moderation fell from 1.92% to 1.72% for Sunburst and rose from 1.49% to 2.14% for Flare, neither change statistically significant, while Flare’s pre-moderation non-violation rate declined significantly and GIF safeguards achieved 77.7% overall recall on the violative GIF evaluation set. Neither model crossed the Bio High or Cyber High threshold in Preparedness evaluations, but High biological capability mitigations were applied as a precaution; provenance tools include C2PA metadata and Google DeepMind’s invisible SynthID watermark.

## Practical use

The report explains version 2.6’s new features, including GIF generation, SVG output, and configurable reasoning effort, alongside its layered safety architecture and numerical adversarial evaluation results, supporting comparisons with earlier models and assessment of the risk boundaries of new features such as GIF generation.

## Evidence and limitations

The safety evaluation uses a fixed set of 3,077 adversarial prompts and automated scoring, so it does not represent the frequency of violative requests or outputs in production traffic; GIF recall applies only to a purpose-built violative GIF set, and violations involving motion remain difficult to detect comprehensively. Preparedness tests were adapted from text evaluations by rendering answers in images, and the report, dated November 4, 2026, describes the safety stack as configured at that time.

[Source](https://deploymentsafety.openai.com/chatgpt-images-2-6/chatgpt-images-2-6.pdf)
