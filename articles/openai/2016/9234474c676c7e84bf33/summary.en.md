---
article_id: 9234474c676c7e84bf33
source_content_hash: 8a1a0f9c87cbb90ef0e46d726514e54245b3c3d674ccb421f2ed5d3b4d9f5caf
source_summary_hash: 39ed1bc06c63446c1b02fd2354f9e7bf35955c90b07a93b43cbf608d72db76e0
generated_at: '2026-11-13T10:56:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: by carefully designing a curriculum, and by increasing model size.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 4b9edbc7ba49440ad6d8c5fabfa32e323037ed95a9519e2730b9dc3cee37ea9c
---

# Extensions and limitations of the neural GPU

The authors extend the Neural GPU to learn more algorithmic tasks by carefully designing a training curriculum and increasing model size, which also required a memory-saving implementation. The model learns decimal arithmetic and generalizes to longer numbers, and handles longer expressions with operator precedence, though for the latter it achieves only partially accurate results in binary representation. Even with near-perfect performance on long-number multiplication, the model fails on highly symmetric atypical inputs such as large amounts of leading zeros.

## Practical use

Provides training strategies for research on algorithm learning, and suggests that evaluation should include specially structured inputs rather than only checking length generalization on random samples.

## Evidence and limitations

The claim of arbitrary-length generalization does not mean correctness on all inputs; the abstract explicitly gives counterexamples, and no full test distribution or error statistics are provided.

[Source](https://openai.com/index/extensions-and-limitations-of-the-neural-gpu)
