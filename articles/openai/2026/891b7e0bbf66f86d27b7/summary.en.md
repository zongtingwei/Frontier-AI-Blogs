---
article_id: 891b7e0bbf66f86d27b7
source_content_hash: 588a57e05f2c054b58ad32b46afe66171c6bb8d18abb7e9cfad5da342289dda2
source_summary_hash: 4a1403f7606c300de9350ef51254cbb45082a86640cdad6c4bd2ef3d636a413a
generated_at: '2026-11-13T10:42:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: developers define a question and its allowed answers, then provide
  context as text, images, or native JSON.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:00+00:00'
  input_hash: 11ea2996c05f0b6df3c070d270e837ae350f3d03ea615257efb348e101f1d709
---

# Build more responsive apps with the Decisions API

The article introduces the Decisions API, based on GPT-6 Luna and generally available at the time, aimed at tasks with clearly bounded answer sets such as classification, routing, and next-step actions; it accepts text, images, and native JSON and returns probabilities, options, or scores. The company reports speed up to 10 times higher than calling the same model through the Responses API, and adds GPT-Live native integration, prompt caching, US and EU regional inference, and up to 400 questions per call to support fast judgments in real-time conversations.

## Practical use

Useful for identifying high-frequency, limited-answer decision points in an application and designing classification labels, judgment criteria, or scoring rules for them, then validating performance against real business samples.

## Evidence and limitations

The 10x speed figure is a company-reported maximum, and the article does not provide full test conditions or an accuracy comparison; pricing, regional support, and availability reflect information at the time of writing.

[Source](https://openai.com/index/decisions-api)
