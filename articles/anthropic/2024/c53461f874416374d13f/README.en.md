# Introducing the Message Batches API

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-10-08

The article introduces the Message Batches API, which at the time supported up to 10,000 requests per batch, completed asynchronously within 24 hours, with input and output token costs 50% lower than standard calls, targeting non-realtime tasks such as summarization, classification, and large-scale evaluation. It was in public beta at launch; a later note says it became generally available in December 2024, with updated batch-processing support status for Amazon Bedrock and Vertex AI.

## Practical use

Offers a reference for cost-versus-wait-time tradeoffs in historical batch summarization, offline data analysis, and model evaluation, and shows a way to reduce the burden of managing parallel realtime requests.

## Evidence and limitations

Batch size, pricing, model support, and processing times are as described at the time of writing and do not reflect current API conditions; Quora's feedback on engineering convenience is a customer's own account.

[Source](https://claude.com/resources/articles/message-batches-api)
