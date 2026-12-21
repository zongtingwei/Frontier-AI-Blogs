# Introducing more enterprise-grade features for API customers

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-04-23

OpenAI announced new enterprise-grade features for API customers. Security additions include Private Link and native multi-factor authentication (MFA), joining existing SOC 2 Type II, SSO, AES-256 encryption at rest, TLS 1.2 in transit, role-based access control, and BAAs for HIPAA-compliant healthcare companies. A Projects feature scopes roles and API keys to specific projects, restricts available models, sets usage and rate limits, and supports service account API keys not tied to individual users; the Assistants API's file_search now ingests up to 10,000 files per assistant (up from 20) with multi-thread parallel queries, enhanced reranking and query rewriting, streaming responses, vector_store objects, per-run token limits, a tool_choice parameter, and support for the fine-tuned gpt-3.5-turbo-0125 model. On cost, GPT-4/GPT-4 Turbo users with sustained TPM usage can request provisioned throughput for 10–50% discounts, and the Batch API runs non-urgent tasks asynchronously at half price with results within 24 hours.

## Practical use

Helps developers and enterprise admins understand available security and compliance configurations (Private Link, MFA), multi-project permission and usage controls, and concrete ways to cut inference costs via the Batch API and provisioned throughput, informing adoption decisions.

## Evidence and limitations

The content reflects feature status as of the blog's 2024 publication; specific discount percentages, rate limits, and file count caps should be checked against official documentation from that time. Discounts require sustained TPM usage and an application, and the Batch API only suits non-urgent workloads returning results within 24 hours.

[Source](https://openai.com/index/more-enterprise-grade-features-for-api-customers)
