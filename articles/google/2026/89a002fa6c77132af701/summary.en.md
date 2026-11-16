---
article_id: 89a002fa6c77132af701
source_content_hash: df6f6bdaf9afae646c470af01ccc43547b50db3283f76cfce1580b76454bd7aa
source_summary_hash: 50a205753698d35eb5ed78e9c1763f86579b1f0372a614c5d7f1eddc8fd62b4e
generated_at: '2026-11-16T11:22:34+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Enabling code execution with Gemini 3 Flash delivers a consistent 5-10%
  quality boost across most vision benchmarks.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:34+00:00'
  input_hash: 4b186dcb375a605c66d0c358f05bc33a2ba95fc80d2ca5505c209c5caa3bf3b6
---

# Agentic Vision in Gemini 3 Flash: Inspecting Images Step by Step with Code

The blog introduced Agentic Vision in Gemini 3 Flash, which uses a Think, Act, Observe loop to generate and execute Python for cropping, rotating, annotating, or performing calculations on images, then returns the results to the context for further inspection. Google reported a 5–10% quality improvement across most vision benchmarks with code execution enabled; the article also cited a building-plan platform reporting a 5% accuracy improvement and demonstrated finger counting and charting data from tables.

## Practical use

The approach offers implementation ideas for identifying small text, inspecting high-resolution building plans, counting objects in images, and calculating from visual data, using image regions and code-generated results to support answers.

## Evidence and limitations

Both the benchmark improvements and the platform example are reported in the article, whose text does not provide full evaluation settings; equivalent gains cannot be assumed for every task. At the time, rotation and visual mathematics still required explicit prompting, while web search, reverse image search, and support for other model sizes remained exploratory or planned.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/agentic-vision-gemini-3-flash)
