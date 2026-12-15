# Building a photorealistic browser game with GPT-6.3 Astra

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-13

The author had GPT-6.3 Astra implement global illumination from first principles to build Afterlight, a walkable browser game set in an abandoned swimming pool. Astra used Three.js with WebGL rendering, wrote a C++ path tracer to precompute lighting (averaging 768 samples per lightmap pixel with up to 5 bounces for the original pool), and wrote GLSL shaders for puddle reflections and a flashlight single-bounce approximation. The first playable scene was delivered in 28 minutes under Persistent mode, with the author iterating on fixes such as z-fighting via screenshot feedback.

## Practical use

Demonstrates a workflow of driving a model to write a full rendering engine via natural-language prompts in Codex Persistent mode, including hybrid solutions for light baking, reflection probes, and planar reflections; it provides directly adaptable starting prompts and a debugging method using screenshots to locate bugs.

## Evidence and limitations

The blog is the author's personal experience published on the official developer site; efficiency figures (28 minutes, 41-minute baking) come from the author's conversation logs and are self-reported results. The scene uses static sunlight design, requiring re-baking to change sun angle or walls; game appearance varies by hardware and browser, and images in the article are standard dynamic range.

[Source](https://developers.openai.com/blog/building-afterlight-with-astra)
