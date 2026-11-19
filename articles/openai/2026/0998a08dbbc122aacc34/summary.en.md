---
article_id: 0998a08dbbc122aacc34
source_content_hash: 5026ed802937909bc3728b69fa87cd89a3835e05a73d1ef8a70eef1231efac35
source_summary_hash: 4a4a0c5dcf23037262286d6eed86d5fd7a9640836d9f0f807c06611564808043
generated_at: '2026-11-18T03:27:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Content warning: this model card discusses child sexual abuse and
  exploitation,'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-18T03:28:41+00:00'
  input_hash: 3f02dbe6d7c495aab5109c7929a3b04bf52934e6d15f5815b331493722925f7f
---

# OpenAI CSAM Image Classifier Model Card

OpenAI is releasing a CSAM Image Classifier free to approved organizations to identify images that may constitute child sexual abuse material, including novel or AI-generated content that known-hash matching can miss. The model uses an internal CLIP image encoder plus a three-layer MLP, trained on controlled human-labeled data (~505k positives, ~913k negatives) built with NCMEC. The API returns two risk scores (likely-csam and likely-csam/gen-ai); sub-category signals for bestiality, sadistic abuse, and toddlers/infants are not exposed externally. At default thresholds, offline held-out precision/recall for likely-csam was 0.991/0.802 (AUROC 0.998) and 1/0.864 for gen-ai; on live ChatGPT traffic at the same thresholds, precision dropped to 0.298 and 0.340 because CSAM is rare online, inflating false positives. On ~1.25M Re-LAION-5B-research open-web images, likely-csam mislabeling was ~4 per million and gen-ai was 0. Demographic analysis showed lower recall for infant and Black-labeled groups, but labels came from an LLM, so this is directional only.

## Practical use

Helps trust-and-safety teams, child protection organizations, and law enforcement understand how to combine the classifier with hash matching, behavioral detection, and human review, including benchmarking, threshold selection (high precision for auto-blocking, balanced for human review), and incremental detection evaluation.

## Evidence and limitations

Scores are not a legal determination of CSAM or a basis for reporting obligations; reports must go through trained human review first. Performance was measured on ChatGPT traffic and may not generalize to other platforms; residual overlap risk exists between training and evaluation sets across years of same-series images; video is untested; BES, SAD, and TOD subcategory signals lack external validation; demographic analysis rests on unverified LLM labels.

[Source](https://deploymentsafety.openai.com/csam-image-classifier/csam-image-classifier.pdf)
