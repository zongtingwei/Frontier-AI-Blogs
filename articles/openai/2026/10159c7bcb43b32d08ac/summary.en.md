---
article_id: 10159c7bcb43b32d08ac
source_content_hash: 1e18cf5b227972cc44f805832bb839160cb35b5777fb121709c3a41f49eea162
source_summary_hash: 12d666b530ec675bdbe1bac6c0a02fed30a16045839aea0203c116ebdbdde863
generated_at: '2026-12-30T03:12:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it can write a prompt for each sound. Astra sends those prompts to
  a new
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-30T03:13:13+00:00'
  input_hash: c6c3f58067fb4bf6e924ef6cfa86c8499912d9614d07f50926f72be41af5477d
---

# How to make your 3D worlds sound better

The post describes how GPT-6.3 Astra in ChatGPT and Codex generates layered soundscapes for 3D worlds: after a scene is described, it writes a prompt for each sound and sends the prompts to a new audio model to generate high-fidelity stereo clips; Astra can also listen to the generated clips and refine prompts or request re-records. Three examples are given: Weightless, rebuilt from ISS schematics, astronaut videos, and audio recordings using audio-video understanding, with a WebAssembly binaural renderer based on HRTF; Thomas Ricouard's Afterlight, which uses convolution reverb and crossfading above/below water for underwater effects; and Justin Ankrom's Razorline, which uses segmented recordings and breathing sounds for a wingsuit-flying atmosphere.

## Practical use

Serves as a practical reference for implementing spatial audio for browser 3D scenes, covering layered prompt-based generation, iterative re-recording based on listening, and real-time mixing with the Web Audio API; all three examples have links to try them online.

## Evidence and limitations

The content is an OpenAI official blog showcasing its own tools and three example projects; the described results come from the company and project authors. Implementation details like binaural rendering and convolution reverb are validated only in these examples, with no third-party evaluation data.

[Source](https://developers.openai.com/blog/how-to-make-your-3d-worlds-sound-better)
