---
article_id: 8914fd3ef0b5b92c8744
source_content_hash: 1027c2044a170b7999fab3970c9c6c25bb03371ca518bd1fb49f8c3783477faf
source_summary_hash: a9949adcfbbc3e2313ee65a311c6a12a81094b93959d6f6c3af72e1ddad6289d
generated_at: '2026-12-03T01:54:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: cutting initial latency down to 0.39 seconds (from over a second
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:50+00:00'
  input_hash: dc53e7dfd9766e1819cce47cecf4ec75a4bc0e25bd9ac62ea25a0007889db9b9
---

# Introducing Gemini 4 Live and Gemini 4 Live Translate

Google introduced Gemini 4 Live, which cuts time-to-first-audio to 0.39 seconds—more than 3x faster than Gemini 3.8 Live—and scores 79.6% on Tau Voice v2 at high thinking level versus 65.1% for the previous model, with custom voice cloning and proactive video support. Gemini 4 Live Translate reduces translation start latency from over 3 seconds to under 2, covers 70+ languages, and adds automatic echo cancellation. Both models offer 2,000+ preset voices via AI Studio and the Gemini Live API, and are deployed in Search Live, Google Translate, Google Meet, and smart glasses.

## Practical use

Developers can use the latency and benchmark data (Tau Voice v2, S2S AutoMQM) to evaluate model choices and build voice agents or real-time translation apps using the live API, proactive video, and preset voice library; general users can see how these features land in Google Translate and Meet.

## Evidence and limitations

Latency and quality figures are Google self-reported benchmark results, and some competitor scores come from those parties' public papers or blogs; evaluation conditions have scope limits (e.g., ProactiveVideoQA uses only WEB and EGO subsets, covering 82.7% of turns), and product availability reflects information at the time of the blog post.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate)
