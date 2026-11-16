---
article_id: 5cd085900610be52dabd
source_content_hash: a80424a7650cc9d8d813a13fab14ee3a35e26ba669224edf6e5f41b867369759
source_summary_hash: 90206a8759e222c9923832ca5dbfe7803571edd74debc38a14b8439be2d1cc78
generated_at: '2026-11-16T12:54:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reduce analysis costs by up to 66% and token consumption by up to 88%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:54:02+00:00'
  input_hash: 6422106fba50af2160e767d58e49a62c1e20b2e03c21dfb9f7abf789375dba68
---

# Introducing Agentic Video Understanding with Gemini

The blog announces agentic video understanding across Gemini 3.7 Flash, 3.6 Flash, and 3.5 Flash-Lite: instead of processing video at a fixed frame rate, the model uses internal tools to dynamically search, scan, and inspect target segments. Official benchmarks show analysis costs reduced by up to 66%, token consumption by up to 88%, and accuracy improved by up to 7%, with the largest gains on long-form video. The feature is available in Google AI Studio and the Gemini Enterprise Agent Platform at standard token pricing with no additional feature fee.

## Practical use

Developers can set processing to agentic in the API configuration for sub-second moment retrieval, long-form needle-in-a-haystack search, anomaly detection, and counting, significantly cutting long-video analysis costs.

## Evidence and limitations

Cost, token, and accuracy figures come from Google's evaluations on standard video benchmarks, i.e., vendor-reported results; real-world partner quotes are presented as images whose details cannot be verified from the text.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-agentic-video-in-gemini)
