---
article_id: c876e3b0ceac1fe4b518
source_content_hash: b86d75876a377dd0e95030f003e364291b26f205ec84db7cb19bca7db560e39c
source_summary_hash: 1fe06c46ecc8f1e740fb5e6558c6f0cc53f982cd23f63c3187a3c4ea94d5861f
generated_at: '2026-12-16T03:44:39+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: It also lowers end-to-end API latency to 120-170 ms.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T03:44:39+00:00'
  input_hash: 556d3b5ad383ffd49116fad8d2e4d56b4795ead305fd9069995b28a258c4f0bb
---

# Gemini Decision 2: Multimodal Decision Modeling and Evaluation

The blog introduces Gemini Decision 2, which takes shared text, image, audio, video, or PDF input and returns probability scores for fixed options in one step, supporting parallel yes/no, multiple-choice, and rubric-scoring questions. Google reports a tied top score of 79 on the Artificial Analysis Decision Index and end-to-end API latency of 120–170 ms; at publication, input cost $0.10 per million tokens and output was free.

## Practical use

It is suited to batch contract and transcript checks, audio-visual judgments, technical grading, agent routing and tool selection, and search or RAG reranking. Billing shared input once per request helps estimate the cost of calls containing multiple questions.

## Evidence and limitations

The score, latency, demonstrations, and Google and early-adopter case studies are company-reported, not independent validation or a guarantee across tasks; claims such as 256K performance are limited to the stated evaluations. Pricing, API access, and enterprise public preview describe the launch state, and the model returns decision scores rather than generating text word by word.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2)
