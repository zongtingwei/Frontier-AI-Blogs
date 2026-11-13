---
article_id: 8188912d11db38a20221
source_content_hash: 9a04002be522b333d822e7c2e921b26306d30f837e1b10dc78f6fd014d866a34
source_summary_hash: c43ea93b29366271ae6020f906490dcbca90037615f4b2761390a1a710343190
generated_at: '2026-11-13T10:47:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Admins authorize a connector once, users inherit access through the
  IdP groups
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:07+00:00'
  input_hash: cf25c454a17d087d38e6932783ab9071bceb1abc119f957d3292c269e183ec34
---

# Centrally manage authorization for MCP connectors

The article describes enterprises configuring MCP connectors centrally through their identity provider: after an admin authorizes a connector once, employees inherit access via existing groups and roles, can use it on first login, and get consistent access across Claude chat, Claude Code, and Cowork. Built on an open MCP extension, it supports centralized revocation, shortened token lifetimes, and enforced enterprise identity. An August update at the top of the article says the feature is generally available, with new support for Datadog, Notion, and Slack.

## Practical use

Provides a reference for planning connector onboarding, managing access through employee onboarding and offboarding, and integrating authorization for self-built MCP services.

## Evidence and limitations

The body still retains Team and Enterprise beta wording, which must be distinguished from the later update at the top. Identity providers and connectors must support the extension, and the security and efficiency claims lack independent verification.

[Source](https://claude.com/resources/articles/enterprise-managed-auth)
