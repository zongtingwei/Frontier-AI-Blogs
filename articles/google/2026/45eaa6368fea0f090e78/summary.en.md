---
article_id: 45eaa6368fea0f090e78
source_content_hash: 48c00cd656dd4085cfe6d81261132487b106450e0abd830ebc58025a61f0b77b
source_summary_hash: d597aee82cc5466a372109ecc048cdd50ab6abf465362b5efb57642f84266c84
generated_at: '2026-11-16T13:04:47+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Today, we’re making it faster and easier to experiment, refine and
  scale your ideas
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:04:47+00:00'
  input_hash: 3695f3d5c6372b213e54e1f069f01fc81969eb561d000a1709d42d06b4805a66
---

# Nano Banana 2 Lite and Gemini Omni Flash for image and video creation

Google released Nano Banana 2 Lite and made Gemini Omni Flash available to developers for the first time. The blog describes Nano Banana 2 Lite as a high-throughput image model with roughly four-second text-to-image latency and a cost of $0.034 per 1K-resolution image; Omni Flash accepts text, image, and video inputs and supports conversational video editing at $0.10 per second of output.

## Practical use

The models can be chained into an image-to-video workflow: generate or refine an image quickly, then use Omni Flash to create and iteratively edit a video. Potential uses include prototyping, e-commerce media, interior design, and high-volume visual drafting.

## Evidence and limitations

At the time of the post, Omni Flash generated 10-second videos, lacked audio-reference upload and scene extension in the API, did not correctly process video references up to three seconds, and had limitations in character consistency across scene changes and pans. Speed, cost, and quality figures are from Google or cited benchmarks; regional and API restrictions require checking the documentation.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-omni-flash-nano-banana-2-lite)
