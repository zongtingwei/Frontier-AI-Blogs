---
article_id: e9da810083fafaeb6d98
source_content_hash: fc3910deac48756726a1e5730a5aa7fdb90c729c74cd46ac5dc9629a2f308494
source_summary_hash: fbafb7cd17c5652c6b4a350e888ebf2ec1ded5665d80d725e5370217bdb2740e
generated_at: '2026-11-16T11:36:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Instead of being asked to authorize all requested permissions at once,
  users can selectively grant access
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:36:54+00:00'
  input_hash: 688eabf4ef2933efa850d7d700f9e66ed2ee6c3a2080bc9a1b3b96c370c620e2
---

# HTTP Google Workspace Add-ons Introduce Granular OAuth Consent

The blog introduces granular OAuth consent for Workspace add-ons built with HTTP endpoints, allowing users to grant individual scopes according to the apps they use; add-ons might request consent again when users access unauthorized functionality, permissions are added, or access has been revoked. The announcement required newly built add-ons after May 27, 2025, to support granular consent and existing add-ons to comply by December 1; rollout began on May 6 and was expected to finish by May 31.

## Practical use

Provides developers with an adaptation timeline and helps design feature access under partial authorization and subsequent requests for additional permissions.

## Evidence and limitations

At the time, the update excluded initial installation by administrators, permission updates through the Admin Console, and Workspace add-ons built in Apps Script. The new screen applied only to new OAuth grants, leaving existing grants unaffected, and administrator controls were unchanged.

[Source](https://workspaceupdates.googleblog.com/2025/05/granular-oauth-consent-in-http-google-workspace-add-ons.html)
