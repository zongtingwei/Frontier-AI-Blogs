---
article_id: dfa11e5e4ef20d0b14f5
source_content_hash: af180da16b173424422fa9e4ad01da340ffb1ea3cc6f9121e1980dc1ce79188d
source_summary_hash: bc1f1041eef97ec18867f5d3abb64b7be715eab8cefa0cde3ec242c2b1ca22d7
generated_at: '2026-12-13T12:41:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: consensus estimates, and private data across 14,000+ companies and
  27 global markets
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:00+00:00'
  input_hash: bcdde58c95810bbb14e2cd3f789da117f6ee4c8b8fdcf5a7db3e10bce965157a
---

# How Kepler built verifiable AI for financial services with Claude

After interviewing 147 financial institutions, Kepler built deterministic infrastructure as a trust and verification layer for AI, with Claude handling explanation and reasoning. In internal evaluations the team says Claude held constraints better over long multi-step tasks and proactively asked analysts to clarify ambiguity; the system uses Opus 4.7 for complex reasoning like intent decomposition and Sonnet 4.6 for high-throughput constrained tasks, plus a self-trained model mapping financial statement labels to standard classification codes with a company-reported 94% accuracy versus 38–46% for other models. The platform indexes 26M+ SEC filings, 50M+ public documents, and 1M+ private documents across 14,000+ companies and 27 markets, letting analysts trace every number back to the source line item.

## Practical use

Demonstrates a 'model reasoning + deterministic computation' separation architecture, including matching models to stages, building automated evaluation pipelines, and provenance/audit logging from day one (SOC 2 Type II certified, ISO 27001 in progress) — a useful reference for deploying AI in highly regulated sectors like finance.

## Evidence and limitations

This is a vendor case study with self-reported data; indexing volume, model comparisons, and the 94% accuracy figure are Kepler's own claims with no third-party audit. Product details reflect the state at publication and real-world performance needs independent verification.

[Source](https://claude.com/resources/articles/how-kepler-built-verifiable-ai-for-financial-services-with-claude)
