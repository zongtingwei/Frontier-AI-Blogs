---
article_id: 4b512fbdde871c84489d
source_content_hash: aedf5aadd212551abea927cdae21b112f7cf36043579704c5dcb211c01dccaeb
source_summary_hash: ae9e6c690eb3dc14747d96804b90830dac60b52a4fa2694852442756a84858ec
generated_at: '2026-12-18T01:54:22+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: mapping medical images, clinical text, and single-cell gene expression
  profiles
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-18T01:54:22+00:00'
  input_hash: b47a90253d9b8e976b4d6024e246e0056799f273a92af0b7cd4a4233bfe62015
---

# EmbeddingGemma for Biomedicine for Local Multimodal Retrieval

The post introduces an open lightweight model based on Gemma 4 that maps medical images, clinical text, and single-cell gene expression into a shared 768-dimensional space for local retrieval, classification, clustering, and RAG with MedGemma 2. Its text-only and text-and-image encoders have 270 million and 440 million parameters respectively and support 8,192 tokens; the official model card reports better baseline performance on 32 of 33 primary benchmarks, while synthetic longitudinal-record question answering reached 95.0% accuracy using the top five retrieved records, close to the 97.4% obtained by directly supplying all relevant records.

## Practical use

Health AI developers can use it for private retrieval, similar-case search, and traceable RAG on hospital servers, workstations, or offline devices, with multiple open deployment tools and examples.

## Evidence and limitations

The benchmark and RAG results come from the official model card and synthetic question-answering evaluations, not wet-lab, clinical-effectiveness, or patient-outcome validation. The four demonstrations are illustrative rather than finished or approved products, and deployment remains subject to usage terms and local task validation.

[Source](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed)
