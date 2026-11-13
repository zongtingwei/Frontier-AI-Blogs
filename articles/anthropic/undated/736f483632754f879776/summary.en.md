---
article_id: 736f483632754f879776
source_content_hash: 3751f2252c6a0e06ca8aa2cae24b3a75cdcd0828c4b07313b9861598996453a9
source_summary_hash: 64836f9e21bcc9b55e424a783804c4e59aac66627505d9bcbb594c72dcb402d1
generated_at: '2026-11-13T10:56:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We find attention heads whose QK matrix rotates one counting manifold
  to align it with the other
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:21+00:00'
  input_hash: 9d5adc1caf7a7abce7595f0ea9172058d672e9cae99cfdca62e0643916508342
---

# When Models Manipulate Manifolds: The Geometry of a Counting Task

Using Claude 3.5 Haiku's fixed-width text line-breaking as a case study, the authors combine sparse features, attribution graphs, and geometric analysis to trace character counting, line-width estimation, and line-break decisions. Counting is represented by curved manifolds in low-dimensional space, with multiple attention heads cooperatively constructing and transforming these representations before combining with next-word length to decide line breaks. Targeted interventions, ablations, and 'visual illusions' from special characters support the mechanistic account and show how discrete features and continuous geometric descriptions are complementary.

## Practical use

Provides a concrete example for mechanistic interpretability spanning feature discovery, synthetic data analysis, and causal intervention; the geometric lens helps simplify explanations built from many features and interactions.

## Evidence and limitations

Main conclusions come from one model on a specific task; aggregation of line width across lines, multi-token words, and uncertainty handling remain incompletely explained. Biological perception analogies do not imply identical mechanisms, and the geometric analysis is not yet a general automated method.

[Source](https://transformer-circuits.pub/2025/linebreaks/index.html)
