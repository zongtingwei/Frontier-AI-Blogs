---
article_id: 9dd1ff43232ba2181f98
source_content_hash: 1e103c5bda1a1e7bead9b76b93ad314e1cdb567753c08efa95f68791311b13d7
source_summary_hash: 77c7a05558d34975f9d05683e352d97fb6d5f212e753766f92b6bdbc7804c849
generated_at: '2026-11-13T10:52:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The gateway is run as a single stateless container deployed on Linux
  and backed by a PostgreSQL database.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:08+00:00'
  input_hash: 71e259f99be4158e33edecc382791da334b6c3fba2f27fb48b53edf949ee1ff6
---

# Introducing the Claude apps gateway for Amazon Bedrock and Google Cloud

The article introduces the then-new Claude apps gateway, designed to unify management of sign-in, policies, permissions, and per-user cost attribution when enterprises use Claude Code via cloud platforms. Running as a stateless container on Linux backed by PostgreSQL, the gateway centrally holds upstream credentials and integrates with enterprise identity providers, supporting policy enforcement, usage telemetry, tiered spending limits, and cross-provider routing. Anthropic states the gateway does not send inference traffic or usage data to Anthropic unless configured to use the Claude API.

## Practical use

Suitable for enterprise platform teams evaluating unified identity access, cost governance, credential management, and multi-cloud inference deployment for Claude Code.

## Evidence and limitations

This is a product architecture and feature description from the time, with no performance, reliability, or security audit results provided; deployment and telemetry collection must be operated by the enterprise itself.

[Source](https://claude.com/resources/articles/introducing-the-claude-apps-gateway)
