---
article_id: f13c842a480003a4086b
source_content_hash: 68150b6beded451536c630967e4a1b4ab3d635cd971276565bdec620dcbe8cf0
source_summary_hash: 185afef767c80c5c2a1adaf63495a650b55cbb2a22aebb4dbdb9575c9ab0db03
generated_at: '2026-11-16T11:22:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: It captures the page number for every piece of indexed information.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:30+00:00'
  input_hash: 4e232c92dcf7ecff27a505c2bfcc2380d12b348105c2b83e4a5db18a303bffac
---

# Gemini API File Search Adds Multimodal Retrieval, Metadata Filtering, and Page Citations

The blog introduced multimodal extensions to Gemini API File Search: Gemini Embedding 2 processed images and text together, enabling applications to retrieve visual content from natural-language descriptions. Custom key-value metadata allowed queries to narrow their scope by attributes such as department or status, while page citations recorded the original page numbers associated with indexed information to help verify answer sources. The article also provided a Python example for creating a multimodal file store, uploading an image, and invoking the retrieval tool.

## Practical use

This provides a reference for designing mixed image-and-text knowledge bases: locate visual materials through semantic retrieval, constrain searches with metadata, and connect answers to sources that people can inspect through page numbers.

## Evidence and limitations

Claims about accuracy, latency, and context savings mainly came from customer testimonials without a shared benchmark or complete test conditions. A customer’s claim of eliminating hallucinations should not be treated as a system guarantee, and page citations do not establish that an answer has been verified.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/expanded-gemini-api-file-search-multimodal-rag)
