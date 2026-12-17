# Seeduplex: Native Full-Duplex Speech Interaction and Interference Suppression

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-09

Seeduplex uses a full-duplex listen-while-speaking framework, jointly modeling speech and semantics to decide whether to reply, wait, or handle interruptions. Relative to Doubao's previous half-duplex model, the official report says false responses and false interruptions in complex scenarios were halved, premature responses fell 40%, endpoint latency dropped about 250 ms, and interruption-response latency fell about 300 ms. Endpoint MOS and dialogue-fluency MOS rose 8% and 12%, respectively. It had fully rolled out on the Doubao App at the time, and A/B testing showed an absolute 8.34% increase in call satisfaction.

## Practical use

The article informs the design of turn-taking, suppression of noise and irrelevant speech, handling of pauses and interruptions, and evaluation of streaming models, training, and high-concurrency engineering.

## Evidence and limitations

The metrics are primarily official self-reports with limited detail on baselines and subjective evaluation, and the A/B result is not a universal causal guarantee. Interruption response slightly exceeded the tested average human-to-human baseline, but overall dialogue fluency remained substantially below real human conversation.

[Source](https://seed.bytedance.com/en/blog/introducing-seed-full-duplex-speech-llm-attentive-listening-robust-interference-suppression-enabling-more-natural-interaction)
