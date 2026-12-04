---
article_id: 1da24b3bd3d560fbe2ce
source_content_hash: 6ec27718696bf0ccd9346bd06c6f703d3f2bba0d5ceef4340000d90c7320d224
source_summary_hash: d504167da36439c7ff957f10b16d1b5e0ec91e9ee7541caeb755c9787071c1b4
generated_at: '2026-12-04T12:16:57+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The Compliance API returns transcripts of those sessions, in beta for
  Enterprise organizations.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:57+00:00'
  input_hash: 6b8c36693e7a77ae4f45375742c5d6d2e9d11e9f1620ef028f016cb4cb58dbd5
---

# Compliance API Adds Transcripts for Sessions on Local Machines

The announcement says Enterprise organizations can use the beta Compliance API to include Cowork and Claude Code sessions on users' machines in audits, with some exceptions. An existing Compliance Access Key can list sessions across the organization, retrieve one session's metadata, or pull its transcript. Separately, Claude API responses carry an `anthropic-workspace-id` header identifying the workspace to which the request resolved.

## Practical use

This lets compliance teams incorporate local work sessions into audit processes and use the response header to verify the workspace associated with an API request.

## Evidence and limitations

The capability was in beta and limited to Enterprise. The announcement does not enumerate the exceptions or specify transcript completeness, latency, or retention rules, so coverage of every local session cannot be assumed.

[Source](https://claude.com/changelog/compliance-api-local-sessions-beta)
