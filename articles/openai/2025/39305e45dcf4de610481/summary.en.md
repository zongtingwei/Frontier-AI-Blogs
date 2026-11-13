---
article_id: 39305e45dcf4de610481
source_content_hash: eb563570b60f0423a252f4781d3fa0520d5c0ae0af3f01e4666cb9a38bdc5578
source_summary_hash: d5d74cbda0941a5ca8784e488ff2983f6817a20b56d75529f24f3aff14e54b06
generated_at: '2026-11-13T10:49:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: standard training and evaluation procedures reward guessing over acknowledging
  uncertainty.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:03+00:00'
  input_hash: f6902b8e2ce40efd4a4dee80b63c304c9d2c1e5807d86b677a8586d0df4b3c18
---

# Why language models hallucinate

The article explains hallucinations through statistical learning and evaluation incentives: pretraining struggles to infer low-frequency arbitrary facts from language patterns alone, while accuracy-only scoring rewards guessing under uncertainty. Using SimpleQA, it shows higher accuracy can come with more errors, and argues evaluations should separately credit correct answers, penalize confident errors, and reward appropriately expressed uncertainty, calling for changes to mainstream benchmark rules.

## Practical use

Provides a reference for designing factuality evaluations: track error and abstention rates alongside accuracy, so score gains from more guessing are not mistaken for improved reliability.

## Evidence and limitations

This is a blog interpretation of related research without full proofs or experimental details. The SimpleQA comparison is a specific benchmark that may not generalize; changing scoring incentives is a proposal, not a validated way to eliminate hallucinations.

[Source](https://openai.com/index/why-language-models-hallucinate)
