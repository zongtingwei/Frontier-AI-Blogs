# Seed LiveInterpret 2.0 Released: An End-to-End Simultaneous Interpretation Model Featuring Ultra-High Accuracy Close to Human Interpreters, Low Latency of 3 Seconds, and Real-Time Voice Cloning

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-24

ByteDance Seed has released Seed LiveInterpret 2.0, an end-to-end simultaneous interpretation model supporting bidirectional Chinese-English speech-to-speech translation. It uses a full-duplex speech understanding and generation framework and was trained through continued training, SFT, and reinforcement learning based on quality and latency rewards, with RL reducing latency by more than 20% compared to the SFT model. The model supports zero-shot real-time voice cloning and can automatically adjust output pacing based on speech clarity to balance quality and latency.

## Practical use

Useful for understanding the technical pipeline of a production-grade simultaneous interpretation model (continued training + SFT + RL) and its evaluation methods, and for comparing latency and quality differences against traditional cascaded interpretation systems. The model can be tried on Volcano Engine, with a technical report available on arXiv.

## Evidence and limitations

Evaluation data mainly comes from the RealSI dataset and internal datasets, with human evaluation organized by ByteDance, so company-reported results require independent verification; it currently only supports bidirectional Chinese-English, with multilingual and complex-scenario capabilities still being expanded.

[Source](https://seed.bytedance.com/en/blog/seed-liveinterpret-2-0-released-an-end-to-end-simultaneous-interpretation-model-featuring-ultra-high-accuracy-close-to-human-interpreters-low-latency-of-3-seconds-and-real-time-voice-cloning)
