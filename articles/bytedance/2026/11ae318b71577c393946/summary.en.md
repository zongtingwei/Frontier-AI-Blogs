---
article_id: 11ae318b71577c393946
source_content_hash: d623e3901347a9c8e92b3c5dc32aed42df64d03bb224f35ca289a4bed39a4447
source_summary_hash: 4f2ac47d5bb552aee5025db56734b76619223d83331facb71ca2e8750a9a0d89
generated_at: '2026-12-16T12:54:06+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Compared with the previous-generation Doubao end-to-end speech model
  based on a half-duplex paradigm
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:06+00:00'
  input_hash: 0e933588992106986a3b1cb23d6364edb3176aef8dd57853778f588375179903
---

# Seeduplex: Native Full-Duplex Speech Interaction and Interference Suppression

Seeduplex uses a full-duplex listen-while-speaking framework, jointly modeling speech and semantics to decide whether to reply, wait, or handle interruptions. Relative to Doubao's previous half-duplex model, the official report says false responses and false interruptions in complex scenarios were halved, premature responses fell 40%, endpoint latency dropped about 250 ms, and interruption-response latency fell about 300 ms. Endpoint MOS and dialogue-fluency MOS rose 8% and 12%, respectively. It had fully rolled out on the Doubao App at the time, and A/B testing showed an absolute 8.34% increase in call satisfaction.

## Practical use

The article informs the design of turn-taking, suppression of noise and irrelevant speech, handling of pauses and interruptions, and evaluation of streaming models, training, and high-concurrency engineering.

## Evidence and limitations

The metrics are primarily official self-reports with limited detail on baselines and subjective evaluation, and the A/B result is not a universal causal guarantee. Interruption response slightly exceeded the tested average human-to-human baseline, but overall dialogue fluency remained substantially below real human conversation.

[Source](https://seed.bytedance.com/en/blog/introducing-seed-full-duplex-speech-llm-attentive-listening-robust-interference-suppression-enabling-more-natural-interaction)
