---
article_id: 8914fd3ef0b5b92c8744
source_content_hash: ebccb518d261e436ca08869af28de13d1626d1ed6ab3f1c78ec366c9b654c017
source_summary_hash: 34005fcbc0cf622571fc6806fe8611bdffc94b4dfff7d66cba7a294175db317e
generated_at: '2026-12-09T00:50:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: cutting initial latency down to 0.39 seconds (from over a second in
  our previous generation)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:50:54+00:00'
  input_hash: 567d49368a75122d03f87d3119ed50b8e31905b72380889a35b4179d2e96267a
---

# Introducing Gemini 4 Live and Gemini 4 Live Translate

Google announced two real-time audio models. Gemini 4 Live cuts first-audio latency from over 1 second in the previous generation to 0.39 seconds (more than 3x faster), raises Tau Voice v2 scores from 65.1% to 79.6% at the high thinking tier, and adds custom voice cloning, proactive video, and real-time visual response. Gemini 4 Live Translate reduces time-to-first-translation from over 3 seconds to under 2, covers 70+ languages, and improves echo suppression; both offer 2,000+ preset voices via Google AI Studio and the Gemini Live API, with rollout planned to the Gemini app, Search Live, Antigravity, Google Translate, Google Meet, and Gemini-built-in smart glasses.

## Practical use

Developers can see the specific latency, reasoning, and translation improvements plus available channels for building voice agents or real-time translation, including the proactive video toggle in AI Studio and Tier 3 project custom voice cloning APIs and deployment scenarios per surface.

## Evidence and limitations

Performance figures (Tau Voice v2, translation benchmarks) are Google's self-reported automated results; the translation benchmarks use 1,500 segments across 12 language pairs (FLORAS, ACL 60/60, MCIF), and the proactive video benchmark covers only part of the ProactiveVideoQA subset. Enterprise features were not yet live at the time, and real-world performance awaits independent verification.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate)
