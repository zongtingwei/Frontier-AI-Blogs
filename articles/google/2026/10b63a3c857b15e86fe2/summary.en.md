---
article_id: 10b63a3c857b15e86fe2
source_content_hash: 574e1b0704d9fc39f4d43c81b08c34794a6c13323e673d725c01e1a7f2ddc251
source_summary_hash: ed32ab139352827c7d464dc16c713e9a78b518e6730e5070bfe01a07591d714f
generated_at: '2026-11-16T11:09:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: organizations can securely automate and programmatically manage their
  list of allowlisted domains
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:46+00:00'
  input_hash: 1f5e778763da997651befb844f253d10b6ea7ec921890ed973f372aabb4ebe3c
---

# Allowlisted Domains API now generally available

The blog announces the general availability of the Google Workspace Allowlisted Domains API. Previously, administrators had to manage the allowlisted domains list manually through the Admin console; now the API, hosted under the Cloud Identity API suite as a top-level resource, enables secure, programmatic management. Core capabilities include CRUD operations (Create, Delete, List, Get) and exact-match filtering within the List API, letting organizations restrict external collaboration to verified, trusted partners and mitigate data exfiltration risks.

## Practical use

Workspace administrators can script automation of trusted external sharing boundaries without manual overhead; configuration requires domain management or domain allowlist management privileges, with documentation available in the Cloud Identity docs.

## Evidence and limitations

Reseller-managed workflows are not currently supported; gradual rollout started August 19, 2026 (up to 15 days); available to all Google Workspace customers; no end-user setting or action is required.

[Source](https://workspaceupdates.googleblog.com/2026/08/allowlisted-domains-api-now-generally-available.html)
