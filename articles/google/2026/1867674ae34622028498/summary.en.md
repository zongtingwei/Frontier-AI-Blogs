---
article_id: 1867674ae34622028498
source_content_hash: a18f897af430ecf6e3e3c6dd6442c12ca0f80430861aafb34dc072551ab7ae3e
source_summary_hash: f5fd0fcb8508efe3c2643b547e943d77b49349ba0b50e115f4eeb01558892592
generated_at: '2026-11-16T15:52:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'delivering performance advancements across software engineering and
  agentic

  knowledge workflows'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:45+00:00'
  input_hash: 15d191846f56d8a80eb7d48cd0f451a948e5cb98d719ca66b15537bc244331ef
---

# Gemini 3.8 Flash Model Card

The report introduces Gemini 3.8 Flash, an iterative update to Gemini 3.7 Flash in the Gemini 3 series, focused on improved software engineering and agentic knowledge workflow performance, with customizable effort levels to balance quality, cost, and latency. It supports text, image, audio, and video input with up to 1M token context and 64K token text output; architecture, training data, and hardware/software details carry over from the Gemini 3.7 Flash model card. Benchmark coverage spans coding, knowledge work, multimodality, long context, computer use, and scientific reasoning, but the report's tables omit specific scores. Safety evaluations show performance broadly comparable to 3.7 Flash: Text to Text Safety -0.4pp, Multilingual Safety +5.4pp (lower is better), Image to Text Safety 0.0pp, Tone +0.2pp, and Unjustified-refusals +1.1pp, with multilingual safety slightly regressed and human review attributing most losses to false positives or non-severe content. Red teaming confirmed child safety met launch thresholds, results were similar or better than 3.7 Flash, and no severe issues were found versus Gemini 3.1 Pro; per the April 2026 Frontier Safety Framework, the model is judged unlikely to reach any Tracked or Critical Capability Levels. Known limitations include hallucinations, ongoing jailbreak resistance work, occasional slowness or timeouts, higher token consumption at high effort, and a March 2026 knowledge cutoff (January 2025 in some domains).

## Practical use

Helps developers and enterprises understand the model's positioning and boundaries before adoption or deployment, including I/O specs (1M context, 64K output, adjustable effort), safety-evaluation deltas versus 3.7 Flash, and knowledge cutoff, for assessing use cases and risks.

## Evidence and limitations

The report lists no specific benchmark scores, requiring external evaluation pages for performance details, and much content (architecture, training data, acceptable use) is only referenced from the 3.7 Flash card. Safety evaluations are automated rather than fully human or red-team covered, the updated methodology makes scores incomparable with earlier model cards, and the September 2026 publication may be revised as the model updates.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-8-Flash-Model-Card.pdf)
