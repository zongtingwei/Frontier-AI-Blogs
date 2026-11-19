---
article_id: dc38574c9239e754dbb3
source_content_hash: 5a51a272fa9fd0e09a959f566e20009586b726eef993b2b8e762197f34c59ee8
source_summary_hash: 747c8573242699b6ca3c29003c3434edcfdb551ce749c4041ec0c829b6a31c90
generated_at: '2026-11-19T05:51:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our model augments the Perceiver with a flexible querying mechanism
  that enables outputs of
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:52:19+00:00'
  input_hash: 5100d84bce5b670fc262101f754e93e6274b484297622950fdc84de6238e2547
---

# Perceiver IO: A General Architecture for Structured Inputs & Outputs

This technical report introduces Perceiver IO, a general attention architecture that scales linearly with both input and output size. It uses a read-process-write design: cross-attention encodes arbitrary input arrays into a fixed-size latent space, processed by self-attention layers, then output query arrays containing position, task, or modality information decode outputs of arbitrary shape and semantics. The key innovation is this flexible query mechanism, allowing the same architecture to produce structured outputs across tasks. Benchmarks include language (MLM pretraining on Wikipedia+C4, GLUE fine-tuning: a tokenizer-free UTF-8 byte model reaches 81.0, a larger Perceiver IO++ reaches 81.8, matching BERT Base's 81.1), optical flow (trained on AutoFlow, Sintel.final EPE 2.42 beats RAFT's 2.57, reported as state-of-the-art at the time), Kinetics-700-2020 video+audio+label multimodal autoencoding (88x to 352x compression), ImageNet (84.5% top-1 after JFT pretraining, without 2D convolutions), StarCraft II (replacing AlphaStar's entity encoder, reducing FLOPs about 3.5x while keeping an 87% win rate), and AudioSet (mAP 44.9). All experiments were implemented in JAX.

## Practical use

Useful for understanding how latent-space attention architectures can replace multiple task-specific networks with one unified model; the report provides query construction, training hyperparameters, and FLOPs breakdowns for each task (appendix tables), with direct reference value for designing tokenizer-free models or handling large structured inputs and outputs.

## Evidence and limitations

Multimodal autoencoding reconstruction quality is sensitive to loss weights, and encoding requires processing all input points simultaneously, with large-scale input scaling left as future work. The optical flow model was trained only on synthetic AutoFlow data, with failure cases on real videos from shadow misdetection and compression artifacts; ImageNet scores depend on large-scale JFT pretraining, and StarCraft II results are based on only 3 experimental runs.

[Source](https://arxiv.org/pdf/2107.14795)
