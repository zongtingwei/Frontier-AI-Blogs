# Gemini 3.8 Audio (Live, Live Extended Thinking, Flash TTS, Flash-Lite TTS) Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/03eec576c3550abe25951f1181c73e25c4223c3ca258c31a0cbaf265aca73cd5.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 24 September 2026

The report introduces the Gemini 3.8 Audio family, released September 2026 and built on Gemini 3 Pro, comprising Live, Live Extended Thinking, Flash TTS, and Flash-Lite TTS. Live and Live Extended Thinking accept audio, image, video, and text input with a context window up to 128K tokens and output audio and text (64K tokens); with Live Avatar enabled they output audio, video, and text (24K tokens), generating natural head movements and voice-synchronized expressive video from configured image and audio inputs. Flash TTS and Flash-Lite TTS accept text input up to 8K tokens and output audio (64K tokens). Models are distributed via the Gemini API, Gemini App, Google AI Studio, and Gemini Enterprise Agent Platform; the report states frontier safety assessments based on Gemini 3.7 Flash found the models did not reach any Tracked or Critical Capability Levels (T/CCL). Knowledge cutoff is January 2025.

## Practical use

Useful for understanding input/output specifications, context windows, distribution channels, Live Avatar usage limits (only several minutes of continuous interaction), and the frontier safety assessment conclusions when evaluating model selection and usage boundaries.

## Evidence and limitations

Details on architecture, training data, hardware/software, risk mitigations, and safety policies are deferred to the Gemini 3 Pro model card, and no specific evaluation numbers or benchmark results are given. The frontier safety conclusion is extrapolated from Gemini 3.7 Flash assessments on the grounds that no meaningful new capabilities were observed, and the report may be revised as models are updated.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-8-Audio-Model-Card.pdf)
