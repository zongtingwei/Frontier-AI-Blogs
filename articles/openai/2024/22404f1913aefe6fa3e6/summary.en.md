---
article_id: 22404f1913aefe6fa3e6
source_content_hash: 337b70802591e404cbc158e36dd8c51dcb8ac9dd8a1ca0fa54e5f40bde946a50
source_summary_hash: bedb2901ff8a9041c6233d3ab60e2ebf725747d073945ab759fa08942975769e
generated_at: '2026-12-21T01:48:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Customers with a sustained level of tokens per minute (TPM) usage on
  GPT‑4 or GPT‑4 Turbo can request access to provisioned throughput
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-21T01:48:57+00:00'
  input_hash: 67e5a3a5e9feb4d569fdc21d4023987f0ff098df1765fa63a8bd44089bd55312
---

# Introducing more enterprise-grade features for API customers

OpenAI announced new enterprise-grade features for API customers. Security additions include Private Link and native multi-factor authentication (MFA), joining existing SOC 2 Type II, SSO, AES-256 encryption at rest, TLS 1.2 in transit, role-based access control, and BAAs for HIPAA-compliant healthcare companies. A Projects feature scopes roles and API keys to specific projects, restricts available models, sets usage and rate limits, and supports service account API keys not tied to individual users; the Assistants API's file_search now ingests up to 10,000 files per assistant (up from 20) with multi-thread parallel queries, enhanced reranking and query rewriting, streaming responses, vector_store objects, per-run token limits, a tool_choice parameter, and support for the fine-tuned gpt-3.5-turbo-0125 model. On cost, GPT-4/GPT-4 Turbo users with sustained TPM usage can request provisioned throughput for 10–50% discounts, and the Batch API runs non-urgent tasks asynchronously at half price with results within 24 hours.

## Practical use

Helps developers and enterprise admins understand available security and compliance configurations (Private Link, MFA), multi-project permission and usage controls, and concrete ways to cut inference costs via the Batch API and provisioned throughput, informing adoption decisions.

## Evidence and limitations

The content reflects feature status as of the blog's 2024 publication; specific discount percentages, rate limits, and file count caps should be checked against official documentation from that time. Discounts require sustained TPM usage and an application, and the Batch API only suits non-urgent workloads returning results within 24 hours.

[Source](https://openai.com/index/more-enterprise-grade-features-for-api-customers)
