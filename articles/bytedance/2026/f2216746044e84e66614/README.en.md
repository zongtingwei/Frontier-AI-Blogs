# Seed Audio 1.0: Scene-Level Audio Creation Model Released by ByteDance Seed

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-20

ByteDance's Seed team introduced Seed Audio 1.0, a unified audio creation model that generates speech, sound effects, and ambience within one scene based on prompts. It supports 100-millisecond-level timing control for dialogue, timbre shaping via text descriptions or authorized reference samples, and generation up to two minutes per run. It covers 20+ languages while keeping timbre consistent across them, using a language model to organize scene semantics and a diffusion-based acoustic generator producing audio in a high-fidelity latent space. Official evaluations report over 90% usable audio rate in most scenes and naturalness MOS above 4.0 for most languages.

## Practical use

Useful for audio/video creators and game or advertising teams to gauge the boundaries of scene-level audio generation: applications include dubbing and lip-sync, multilingual localization, and podcast or short-drama audio production; the unified language-model-plus-diffusion architecture is also a reference point. The model was available for trial via BytePlus at the time.

## Evidence and limitations

Evaluation figures come from the company's own A/B subjective tests, human-rated MOS, and usability statistics, with no third-party reproduction. Fine-grained timing control applies only to character dialogue (sound effects, ambience, and music are not yet supported), and as a product introduction, real quality requires hands-on verification.

[Source](https://seed.bytedance.com/en/blog/from-speech-to-audio-creation-introducing-the-seed-audio-1-0-audio-creation-model)
