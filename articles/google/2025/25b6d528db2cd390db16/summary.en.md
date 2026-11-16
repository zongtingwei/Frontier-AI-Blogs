---
article_id: 25b6d528db2cd390db16
source_content_hash: 246b23ef1c5ce8c137271f5ca96ffaa6a4d74aadeb77d5897fbdc2ed1c08fb75
source_summary_hash: 5e9ba6fb36e9438878aa9da4cd33677a29794bf0690eb5dfcf612874fa3cc450
generated_at: '2026-11-16T11:21:49+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Internal evaluations show that using both tools together results in
  a significant improvement in response quality
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:50+00:00'
  input_hash: 82b45d326dfcf2872e3d2397af1e7f7df2f48061b0a915bc688b59b38a5f9c99
---

# Gemini API adds Google Maps grounding for location-based answers

The blog announced general availability of the Google Maps tool in the Gemini API, combining Gemini reasoning with data from more than 250 million places for itinerary planning, local recommendations and place-specific questions. Developers could enable the tool in requests, supply coordinates, retrieve source information and use a returned context token to display an interactive Maps widget; requests could also include Google Search, with internal evaluations reporting significantly better response quality from combining the tools than from using either alone.

## Practical use

Provides an integration example for location-aware applications and explains how to combine Maps addresses, opening hours and reviews with event and news information from the web.

## Evidence and limitations

The quality improvement comes from internal evaluations without disclosed evaluation datasets, metrics or effect sizes. Place-based answers may draw on user reviews, and the article provides neither accuracy rates for individual use cases nor complete model and pricing lists.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/grounding-google-maps-gemini-api)
