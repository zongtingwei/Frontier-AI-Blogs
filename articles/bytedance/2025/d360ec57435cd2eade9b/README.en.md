# Seed LiveInterpret 2.0: Low-Latency End-to-End Chinese-English Interpretation

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-24

The blog introduces Seed LiveInterpret 2.0, an end-to-end bidirectional Chinese-English simultaneous interpretation model. Its full-duplex framework interprets while listening and supports zero-shot voice cloning; continual training, supervised fine-tuning on human annotations, and reinforcement learning with reward models balance quality and latency. Official results report accuracy above 70% in multi-speaker conferences and above 80% for single-speaker discourses, with an average speech-to-speech score of 66.3 and latency of 2.53 seconds; a technical report and Volcano Engine access were available at publication.

## Practical use

It offers design and training references for Chinese-English conference interpretation, cross-language speech interaction, and joint quality-latency evaluation.

## Evidence and limitations

Results come from official evaluations on RealSI across ten domains and on public and internal sentence-level datasets. The 66.3 score combines accuracy, latency, speech rate, pronunciation, and fluency rather than measuring accuracy alone. At publication, only bidirectional Chinese-English interpretation was supported, while extremely complex scenarios and voice stability still required improvement.

[Source](https://seed.bytedance.com/en/blog/seed-liveinterpret-2-0-released-an-end-to-end-simultaneous-interpretation-model-featuring-ultra-high-accuracy-close-to-human-interpreters-low-latency-of-3-seconds-and-real-time-voice-cloning)
