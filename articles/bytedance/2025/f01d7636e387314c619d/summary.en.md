---
article_id: f01d7636e387314c619d
source_content_hash: e99c7e234c0975f800cadc4dd294438686bd78abf45b298695de79a41b4fdb46
source_summary_hash: 1e0de830e14b1bbf75dc1ab93cda17d7efe4b180593ea8a33de758b3c172c84d
generated_at: '2026-11-16T08:45:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: BAGEL is a Unified Multimodal Model for both understanding and generation
  with 7B activated parameters
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:56+00:00'
  input_hash: 9a41112e4c025e56b1bfc55ec834f26394b9177efac25082328af541df9b0943
---

# Seed Research | BAGEL: The Open-Source Unified Multimodal Model - An All-in-One Model!

ByteDance's Seed team open-sourced BAGEL, a unified multimodal understanding and generation model using a Mixture-of-Transformer-Experts (MoT) architecture with 7B activated parameters (14B total), pretrained on interleaved text, image, and video data. The team reports it outperforms previous open-source unified models on MMBench, MMMU, GenEval (88%), GEdit-Bench, and IntelligentBench (44.9); with chain-of-thought, WISE improves by 0.18 to 0.70 and IntelligentBench rises to 55.3. They also describe a three-phase emergence pattern: basic generation around 1.5T tokens, basic editing at 2.5T-3.5T tokens, and after 3.5T tokens complex abilities like free-form editing, future frame prediction, 3D manipulation, and world navigation.

## Practical use

Model weights, code, and a demo platform are open-sourced, enabling research into unified multimodal architectures, interleaved-data pretraining, emergence patterns, and reproduction of understanding, generation, editing, and style transfer; the three-phase emergence analysis offers reference for sizing multimodal training data.

## Evidence and limitations

Benchmark scores and the emergence-phase conclusions come from the team's own evaluations, and the claim of ranking just behind GPT-4o on WISE is based on selected benchmarks without independent third-party verification; emergence abilities rest on team demonstrations and a self-created benchmark (IntelligentBench).

[Source](https://seed.bytedance.com/en/blog/seed-research-bagel-the-open-source-unified-multimodal-model-an-all-in-one-model)
