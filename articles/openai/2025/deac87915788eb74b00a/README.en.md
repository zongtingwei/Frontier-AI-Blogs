# Turning contracts into searchable data at OpenAI

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-29

OpenAI's internal finance and engineering teams built a contract data agent to handle contracts that grew from hundreds to more than a thousand per month. The workflow has three steps: ingesting files such as PDFs, scans, and phone photos; using retrieval-augmented prompting to extract structured data and flag non-standard clauses; and having finance experts review and confirm ASC 606 classification. The company reports review time was cut in half, results were ready overnight, and headcount did not need to grow with contract volume.

## Practical use

Demonstrates a concrete workflow design for AI document parsing in financial contract management, including structured outputs, citation annotations, and expert review, useful as a reference for similar high-volume document tasks.

## Evidence and limitations

This is an OpenAI internal use case; performance figures such as halved review time and capacity in the thousands are company-reported without independent verification. The post does not specify model versions or technical implementation details.

[Source](https://openai.com/index/openai-contract-data-agent)
