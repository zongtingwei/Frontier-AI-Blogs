---
article_id: deac87915788eb74b00a
source_content_hash: 16309f1bdaab43e84f851d49d6bbebef8d4fdb70fd6247b394a85cca0b32a6b8
source_summary_hash: 759ee03c9f3b09d902d51cbb0f0df7d09ebe0999c33b42e05291ca31a1ac71db
generated_at: '2026-11-13T10:49:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Finance experts review the structured output, complete with annotations
  and references for any non-standard terms.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:48+00:00'
  input_hash: d8584f7ab6ad0f497fc02a2d140344db1856c7834e024b31b711750e4e82b1ed
---

# Turning contracts into searchable data at OpenAI

The article describes OpenAI's internal contract data agent, which unifies PDFs, scans, and photos with handwritten edits as inputs, then extracts structured terms via retrieval-augmented prompting. The system provides explanations and citations for non-standard terms, finance experts review and confirm ASC 606 classifications, and outputs go into a data warehouse for querying and analysis. The company reports review time halved, data ready overnight, and says the architecture supports procurement, compliance, and month-end close workflows.

## Practical use

Offers a reference implementation path for contract processing: unified inputs, on-demand retrieval, extraction with evidence, human judgment, and structured warehousing, focused on reducing repetitive entry.

## Evidence and limitations

This is an OpenAI-internal-only case; the efficiency gains are company self-reported with no sample scope, measurement method, or extraction accuracy given, and the system should not be assumed able to complete accounting judgments independently.

[Source](https://openai.com/index/openai-contract-data-agent)
