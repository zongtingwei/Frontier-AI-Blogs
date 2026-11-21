---
article_id: a7656926765155cf4a82
source_content_hash: 2f570931fa921b142bbb9ccc714cddd71c00c3e9d52f0777921bc31c7bd4914d
source_summary_hash: 553a380f26d3fcbe310415102102f4018cfc41a61fe5e26f79f375b21a3b91ac
generated_at: '2026-11-21T03:17:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: offering up to 4.5× faster token generation in Codex
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:18:09+00:00'
  input_hash: d72d0495ef3154e54658a6942cf5505163c3aed69c220ec149a5ae8126a10040
---

# How I stay in the flow with Ultrafast

The author shares practices for fast iteration in Codex's Ultrafast mode (launched with GPT-6.2 Astra and Sol, offering up to 4.5× faster token generation) across UI development, slides, and document editing: pairing it with hot-reload dev servers, in-app browser previews, short tasks, annotations, queued dictation, and Light/Low reasoning. They note overall speedup is limited when time is dominated by tool calls like builds, tests, compilation, or image generation: in an Android timer example, Standard took 16.7 seconds vs Ultrafast at 15.7, with ~13 seconds in unchanged testing time.

## Practical use

Offers a concrete method for judging when Ultrafast helps and doesn't, plus specific fast-iteration techniques. API users can set service_tier to ultrafast and measure end-to-end latency, favoring low tool-wait scenarios like doc Q&A, quick tool calls, and voice.

## Evidence and limitations

Data comes from the author's personal workflow and an official single-task example (average of three runs); the speedup depends on the ratio of model generation to tool-wait time and isn't universal. API promo pricing of 3× Standard runs until Feb 28, 2027, then reverts to 6×, which is time-bound pricing information.

[Source](https://developers.openai.com/blog/how-i-stay-in-the-flow-with-ultrafast)
