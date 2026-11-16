---
article_id: 89663ffef26128502cb6
source_content_hash: e1b9768803f7d1acdfdeb0943da436552e97397305252b0d5a5f59230c6ba30d
source_summary_hash: 64bfa66121ae7e4324f996c1e3a18b38d5dbb83f19d2b2579cce2eeb300c7703
generated_at: '2026-11-16T11:12:01+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: the Compressive Transformer instead compacts them into a compressed
  memory
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:01+00:00'
  input_hash: 334c7f396af96c16c99a4a5e9ec682b15433d17da1aca65334006e04e418e19f
---

# Compressive Transformer and the PG-19 Long-Range Memory Benchmark

The blog introduces both the Compressive Transformer long-range memory model and PG-19, a book-level language-modelling benchmark. The model retains TransformerXL-style short-term activation memory, then uses a neural network guided by an auxiliary loss to compact older activations into retrievable compressed memory. PG-19 contains approximately 28,000 Project Gutenberg books published before 1919, with very little preprocessing. The official report describes then-state-of-the-art results on WikiText-103 and Enwik8 relative to published work without additional training data, with the largest gain on PG-19 long-context book text.

## Practical use

It supplies a dataset and compressed-memory baseline for long-context language modelling, alongside experiments on speech, rare words, and a reinforcement-learning memory task.

## Evidence and limitations

These advantages are computational modelling results on specific benchmarks. Although conditional continuations become more coherent, the model lacks real-world-grounded language understanding, and the work does not demonstrate lifelong reasoning across days or years.

[Source](https://deepmind.google/blog/a-new-model-and-dataset-for-long-range-memory)
