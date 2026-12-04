---
article_id: 45632bc0010f82746c97
source_content_hash: 5fb9f0c554cf9402427f200b4b931fc75ddb39256913e3382f5a78b7145651bf
source_summary_hash: 12d7bd5516db5b89b512fa3c846cfbbdf356975382495ae0a7d2495fb6228773
generated_at: '2026-12-04T12:17:29+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Organizations on the Claude Platform can now encrypt certain data at
  rest with a key they own
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:29+00:00'
  input_hash: feb041caa2dd23dd4c2c000d65ad4ceb019bd9191808d4f8f613f3639f2905a5
---

# Customer-Managed Encryption Keys on the Claude Platform

The post explains that Claude Platform organizations can encrypt certain data at rest using their own keys in AWS KMS or Google Cloud KMS. They can rotate and revoke keys and log key operations in their KMS; CMEK covers the Claude API and Claude Console, and admins attach keys to individual workspaces through the Console or Admin API after obtaining access.

## Practical use

Organizations can manage key lifecycles and operation logs in supported workspaces and deploy CMEK workspace by workspace.

## Evidence and limitations

Coverage is limited to certain at-rest data and the two named KMS services, and access requires contacting the Anthropic account team. Revocation effects are defined in the CMEK documentation, while workspaces without a key are unaffected.

[Source](https://claude.com/changelog/customer-managed-keys-claude-platform)
