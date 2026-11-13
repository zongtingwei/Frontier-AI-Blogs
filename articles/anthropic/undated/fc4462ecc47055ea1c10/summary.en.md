---
article_id: fc4462ecc47055ea1c10
source_content_hash: b7edb12e545134c9c60a46cc5c69235b6ece637e5ee4dc8e40688864c216d2eb
source_summary_hash: b87da6ae67d29d0a2169147c086d05edb931cf1a96ca7fc6d5be4f6720d6f99f
generated_at: '2026-11-13T10:51:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Any action with a financial or customer relationship impact requires
  user confirmation.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:00+00:00'
  input_hash: 9b98bbd757cfe1d6d1d25ea08b4cd431823322f7d65d3ec8cf99d41fe958709d
---

# How Qonto delegates financial admin for small businesses with Claude on Amazon Bedrock

Qonto accesses Claude via Amazon Bedrock, routing by task complexity: operational agents prepare transfers, salary payments, and invoices, while analytical agents answer transaction and cash-flow questions. The company reports 2x, 3x, and 5x speedups for transfers, invoice creation, and payroll respectively. Any action affecting finances or customer relationships requires user confirmation, with the most sensitive scenarios also adding deterministic checks and retaining final decision authority.

## Practical use

Provides a design reference for financial agents combining task division, model routing, batch processing, and human confirmation.

## Evidence and limitations

Speedup figures and the large-transfer case come from company statements without disclosed methodology or error rates. Vendor-level compliance descriptions are not full compliance validation, and reconciliation and proactive alerts remain planned.

[Source](https://claude.com/customers/qonto)
