---
article_id: b20b3e8f92bfa6d99c9d
source_content_hash: ebf49397eadb2b2053e6242427fa98028f7804c99405c2d37645d4c0e5754c7f
source_summary_hash: 9df5c755f94efcc3f715ce8af9c4a53cc3bff6b479993b1caa86595603ffacfc
generated_at: '2026-11-13T15:53:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Sparse patterns showed increased speed and also better
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 2614d6f39af0ccf9a19185f4b7872fd6c7426822d12c92df99378b760e57282a
---

# Sparse Transformer: Generating Long Sequences with Sparse Attention

The report introduces Sparse Transformer, which factorizes full attention into strided and fixed sparse connections that transmit information across positions over multiple steps, reducing attention complexity from O(n²) to O(n√n) for the two-dimensional factorization studied; pre-activation residual blocks, depth-scaled initialization, recomputation during backpropagation, and specialized sparse kernels support deeper networks and longer sequences. Treating images, text, and raw audio as discrete sequences, it reports density-modeling results of 2.80 and 3.44 bits/dim on CIFAR-10 and ImageNet 64×64, outperforming the listed prior results, and 0.99 bits/byte on Enwik8, matching a larger Transformer-XL; attention-pattern effectiveness depends on the data, with fixed attention working well in this text experiment and strided attention performing substantially worse. Audio experiments span 65,536 to 1,048,576 steps, but memory constraints force parameter counts down from 152 million to 3 million while bits/byte worsens from 1.97 to 2.99, and the authors observe declining sample quality at longer lengths, so the million-step result demonstrates scalability rather than high-quality million-step generation.

## Practical use

The work provides a combined reference for sparse attention, deep-network training, and memory optimization in long-sequence autoregressive models. Its cross-modal comparisons show why connection patterns should match data structure and why likelihood, computational cost, and generation quality should be evaluated separately.

## Evidence and limitations

Density-modeling metrics do not establish semantic generation quality, and judgments of sample coherence largely reflect the authors' observations. The main ImageNet metric comes from a single run, audio results are not directly compared with prior work because of unclear data-processing details, and extremely long sequences require substantially reduced model capacity.

[Source](https://arxiv.org/pdf/1904.10509)
