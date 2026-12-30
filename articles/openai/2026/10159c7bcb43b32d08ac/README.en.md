# How to make your 3D worlds sound better

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-29

The post describes how GPT-6.3 Astra in ChatGPT and Codex generates layered soundscapes for 3D worlds: after a scene is described, it writes a prompt for each sound and sends the prompts to a new audio model to generate high-fidelity stereo clips; Astra can also listen to the generated clips and refine prompts or request re-records. Three examples are given: Weightless, rebuilt from ISS schematics, astronaut videos, and audio recordings using audio-video understanding, with a WebAssembly binaural renderer based on HRTF; Thomas Ricouard's Afterlight, which uses convolution reverb and crossfading above/below water for underwater effects; and Justin Ankrom's Razorline, which uses segmented recordings and breathing sounds for a wingsuit-flying atmosphere.

## Practical use

Serves as a practical reference for implementing spatial audio for browser 3D scenes, covering layered prompt-based generation, iterative re-recording based on listening, and real-time mixing with the Web Audio API; all three examples have links to try them online.

## Evidence and limitations

The content is an OpenAI official blog showcasing its own tools and three example projects; the described results come from the company and project authors. Implementation details like binaural rendering and convolution reverb are validated only in these examples, with no third-party evaluation data.

[Source](https://developers.openai.com/blog/how-to-make-your-3d-worlds-sound-better)
