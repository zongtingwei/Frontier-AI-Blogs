---
article_id: 47a1d2ef5447d4f7f008
source_content_hash: 760b373040fc19bb9231a8b34b0c87585c8ee18c61386b62cac3030ee2c22f1f
source_summary_hash: 817efdcbf1ed557eb713bd218ec7dba360030433dc12a1353101ced3455a884d
generated_at: '2026-12-13T12:41:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: processed over 22,000 surgical cases annually across 14 hospitals,
  with inter-rater reliability reaching 98-99%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:50+00:00'
  input_hash: 28094d72431000bd63a25a738b5348dd721bc927e1e683791ae25976e8506ec6
---

# How Carta Healthcare gets AI to reason like a clinical abstractor

Carta Healthcare's Lighthouse platform uses Claude (via Amazon Bedrock) to convert medical records into registry data. Its key lesson is context engineering: assembling the right documents, time windows, and priorities for each data point at runtime, such as anchoring a pre-surgical glucose reading to the surgery start time. After early NLP approaches failed to reproduce clinical judgment, the switch to LLMs enabled processing of over 22,000 surgical cases per year at a large health system, with 98-99% inter-rater reliability.

## Practical use

Offers a reference for teams building medical document extraction or similar production AI systems: designing context construction, building fine-grained evaluations that localize errors, and letting clinical experts iterate by editing prompts, cutting per-registry rollout time from months to about a week.

## Evidence and limitations

The data are vendor-reported and from an official customer case; the 98-99% figure is inter-rater reliability in a specific surgical case scenario and does not generalize to other clinical tasks or hospitals. As a vendor-published use case, it lacks independent verification.

[Source](https://claude.com/resources/articles/carta-healthcare-clinical-abstractor)
