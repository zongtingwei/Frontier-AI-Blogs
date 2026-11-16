---
article_id: efaf8ecbfa354292dacd
source_content_hash: d6fecb6fc7d9174d478e4d6364c3ee2874a51911380bcd3ef12b2e025a0d93a5
source_summary_hash: d7475f9a3d0abdd14d6c70f411beec4a6b93a0dfaed4d591debb96b88288de3f
generated_at: '2026-11-16T11:35:17+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When Google Workspace gets a signal to revoke a session, the user's
  session is automatically invalidated
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:19+00:00'
  input_hash: 02601cd81f266d3cdacfd863a2509f311d0bcfa4efd28675044cec85daba476c
---

# Google Workspace tests SSF security-signal reception and session revocation in closed beta

The blog described Google Workspace implementing an SSF Receiver to ingest CAEP signals, supporting the OpenID Foundation’s standardized cross-system communication between security platforms. The closed beta used session revocation as an example: receiving a revocation signal automatically invalidated the user’s session to reduce access time for a potentially compromised session; at the time, Enterprise Plus customers and interested security-platform partners were invited to apply, with gradual onboarding planned.

## Practical use

It provides an integration reference for administrators and security platforms assessing tests of cross-system session revocation through CAEP signals sent to Workspace.

## Evidence and limitations

The feature was in closed beta, applying did not guarantee admission, customer eligibility was listed as Enterprise Plus, and there was no end-user setting. The source provided no measurements of response latency or reductions in security incidents.

[Source](https://workspaceupdates.googleblog.com/2025/09/enhancing-security-outcomes-shared-signals-framework-beta.html)
