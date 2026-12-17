---
article_id: 03abeb511b2560a4370a
source_content_hash: b82d73e001ecf5b2ca23ec0f83b0fbbd3dc2eb0ea5eac798b47516108d87839c
source_summary_hash: a3f2eb34a19fa818ea098c985b51217324ae811a18ee366c113b7ee114d3eeed
generated_at: '2026-12-16T12:53:53+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Seed1.6 models demonstrated competitive performance across diverse
  benchmarks.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:53+00:00'
  input_hash: ab8ba330d92f7fe56bdd178f610e432439e1bb648b830b5f3e0d46eb6ac39a8b
---

# Multimodal Training and Adaptive Reasoning Techniques in Seed1.6

The blog introduces the Seed1.6 series. Its sparse MoE pre-training uses 23B active and 230B total parameters, followed by text, multimodal mixed, and long-context training to support a 256K window. Post-training produces Seed1.6-Thinking and Adaptive CoT; the latter uses reinforcement-learning rewards to control thinking across FullCoT, NoCoT, and AdaCoT, while parallel decoding raises the BeyondAIME score by eight points. The team also reports generalization tests on Gaokao and JEE Advanced, with higher-resolution image-text inputs raising the science total from 648 to 676.

## Practical use

It is useful for studying multimodal continual pre-training, RFT/RL post-training, difficulty-dependent CoT triggering, and parallel decoding, as well as evaluation designs involving human-reviewed Gaokao grading and repeated JEE sampling.

## Evidence and limitations

Most results were tested or supplied by the Seed team, and some external-model data came from other reports rather than a uniform independent evaluation. Gaokao used unofficial online materials, and blurry images affected Chemistry and Biology. All models were assumed to receive full English listening scores, while DeepSeek R1 received text only.

[Source](https://seed.bytedance.com/en/blog/introduction-to-techniques-used-in-seed1-6)
