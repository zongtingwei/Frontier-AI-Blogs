# Turning contracts into searchable data at OpenAI

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-29

The article describes OpenAI's internal contract data agent, which unifies PDFs, scans, and photos with handwritten edits as inputs, then extracts structured terms via retrieval-augmented prompting. The system provides explanations and citations for non-standard terms, finance experts review and confirm ASC 606 classifications, and outputs go into a data warehouse for querying and analysis. The company reports review time halved, data ready overnight, and says the architecture supports procurement, compliance, and month-end close workflows.

## Practical use

Offers a reference implementation path for contract processing: unified inputs, on-demand retrieval, extraction with evidence, human judgment, and structured warehousing, focused on reducing repetitive entry.

## Evidence and limitations

This is an OpenAI-internal-only case; the efficiency gains are company self-reported with no sample scope, measurement method, or extraction accuracy given, and the system should not be assumed able to complete accounting judgments independently.

[Source](https://openai.com/index/openai-contract-data-agent)
