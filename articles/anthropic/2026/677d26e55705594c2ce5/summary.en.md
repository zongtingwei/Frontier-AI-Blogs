---
article_id: 677d26e55705594c2ce5
source_content_hash: 35ac0e58eaa26c7611fd06ea8f4a9dc0fe34241e8389a4f38e166837eaace008
source_summary_hash: 7723ea2d8ab88698a894fe50edeb391a0a1bb59b7a038a1461c9276e46b2efe4
generated_at: '2026-12-04T12:17:22+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: encrypt certain new Claude data at rest, such as chats
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:22+00:00'
  input_hash: 61eb19e423da0fd31c05a197036bec3587661150494f758916742d95ca656f9a
---

# Customer-Managed Encryption Keys for Claude Enterprise

The changelog says eligible Claude Enterprise organizations could then encrypt certain new Claude data at rest, including chats, projects, and files, with a key in their own cloud account instead of an Anthropic-managed key. The key could be revoked, with coverage explained in the CMEK documentation; CMEK was generally available on claude.ai and in Claude Code in the terminal, and access required contacting the Anthropic account team. After Anthropic enabled CMEK, an Owner or Primary Owner connected a key, and only content stored afterward was encrypted with it.

## Practical use

This supports evaluation of customer-held keys, revocation, and the deployment process for encryption at rest.

## Evidence and limitations

It applied only to eligible organizations and certain new data, encrypting content stored only after enablement and key connection; the effects and coverage of revocation require the CMEK documentation.

[Source](https://claude.com/changelog/customer-managed-keys-claude-enterprise)
