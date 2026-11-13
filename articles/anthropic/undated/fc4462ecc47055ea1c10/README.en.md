# How Qonto delegates financial admin for small businesses with Claude on Amazon Bedrock

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Qonto accesses Claude via Amazon Bedrock, routing by task complexity: operational agents prepare transfers, salary payments, and invoices, while analytical agents answer transaction and cash-flow questions. The company reports 2x, 3x, and 5x speedups for transfers, invoice creation, and payroll respectively. Any action affecting finances or customer relationships requires user confirmation, with the most sensitive scenarios also adding deterministic checks and retaining final decision authority.

## Practical use

Provides a design reference for financial agents combining task division, model routing, batch processing, and human confirmation.

## Evidence and limitations

Speedup figures and the large-transfer case come from company statements without disclosed methodology or error rates. Vendor-level compliance descriptions are not full compliance validation, and reconciliation and proactive alerts remain planned.

[Source](https://claude.com/customers/qonto)
