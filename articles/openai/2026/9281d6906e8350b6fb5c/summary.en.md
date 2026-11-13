---
article_id: 9281d6906e8350b6fb5c
source_content_hash: 2325f5d5a78f50725e6348939d717eece4a77a70ad489bbb4c40652096d57ff4
source_summary_hash: f497b1d9a94a8c9a5cc1fb9dd234259507edebd0bf2682986d8c18469659b690
generated_at: '2026-11-13T10:46:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Across all tasks in the BAR, the improvement averaged about 3%.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:09+00:00'
  input_hash: d55761fabe35edd907bca6e646506b859ceb8719117910b1d31da80d07111e1a
---

# Legora reviewed 41 documents in minutes with GPT-6 Astra

Legora used GPT-6 Astra to run a single agent review reconciling 41 documents' financial statements, comparing supporting line items and leaving an audit trail. The company reports nearly 40% improvement over a baseline with the previous model on this workflow, finding all four seeded errors including a £500,000 discrepancy in a revenue note; average improvement across all BAR tasks was about 3%, and final judgments remain with legal professionals.

## Practical use

Shows how multi-document review can produce item-level records for expert re-checking, a useful design for preliminary checks in financial, audit, or compliance workflows.

## Evidence and limitations

Results come from Legora's own benchmark and case reporting. Detecting four seeded errors does not mean all errors would be caught in real business use, and the nearly 40% gain on one task does not represent overall task performance.

[Source](https://openai.com/index/legora-financial-statement-review-with-astra)
