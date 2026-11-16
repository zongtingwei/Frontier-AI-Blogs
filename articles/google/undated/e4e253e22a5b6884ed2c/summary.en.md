---
article_id: e4e253e22a5b6884ed2c
source_content_hash: 86bc96cdf66e32278c2f036d43ebee194c7130d608037b471193b066403104cd
source_summary_hash: 95d79eb243f8773e2d76aae2722fb7ae39d18d864c6ad71cafd5c83bebdf5b65
generated_at: '2026-11-16T15:51:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini 3.8 Audio is based on Gemini 3 Pro.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:45+00:00'
  input_hash: 46710a81b55738d4b4af4d562fe57cb642029676982118997a72dbc80923ab87
---

# Gemini 3.8 Audio (Live, Live Extended Thinking, Flash TTS, Flash-Lite TTS) Model Card

The report introduces the Gemini 3.8 Audio family, released September 2026 and built on Gemini 3 Pro, comprising Live, Live Extended Thinking, Flash TTS, and Flash-Lite TTS. Live and Live Extended Thinking accept audio, image, video, and text input with a context window up to 128K tokens and output audio and text (64K tokens); with Live Avatar enabled they output audio, video, and text (24K tokens), generating natural head movements and voice-synchronized expressive video from configured image and audio inputs. Flash TTS and Flash-Lite TTS accept text input up to 8K tokens and output audio (64K tokens). Models are distributed via the Gemini API, Gemini App, Google AI Studio, and Gemini Enterprise Agent Platform; the report states frontier safety assessments based on Gemini 3.7 Flash found the models did not reach any Tracked or Critical Capability Levels (T/CCL). Knowledge cutoff is January 2025.

## Practical use

Useful for understanding input/output specifications, context windows, distribution channels, Live Avatar usage limits (only several minutes of continuous interaction), and the frontier safety assessment conclusions when evaluating model selection and usage boundaries.

## Evidence and limitations

Details on architecture, training data, hardware/software, risk mitigations, and safety policies are deferred to the Gemini 3 Pro model card, and no specific evaluation numbers or benchmark results are given. The frontier safety conclusion is extrapolated from Gemini 3.7 Flash assessments on the grounds that no meaningful new capabilities were observed, and the report may be revised as models are updated.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-8-Audio-Model-Card.pdf)
