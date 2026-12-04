---
article_id: 97b94df4c8a80b5c0cfd
source_content_hash: 3f826aba919fbac08711bc8e2da0ca2b0b04b3804da5980ab65e6c4b13af44ff
source_summary_hash: 4cfce1d8d69e4e345fe391ef68a1ffe80acd6d1ae95f93d6516da8ba85ff4bb2
generated_at: '2026-12-04T12:18:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: stop working when you leave the organization or the service account
  is archived
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:19:48+00:00'
  input_hash: 1345a5e2dce7581da837b4493ca65610230489daf6233bf49e429ad064973d94
---

# You can now create personal and service account keys in the Console

The Claude Console added personal and service account keys. Both key types run with the identity and permissions of their associated account, stop working automatically when the user leaves the organization or the service account is archived, and make it easier for admins to track usage by account. Keys can be scoped to a single workspace, or used on admin endpoints across all workspaces the account can access.

## Practical use

Helps developers and admins understand the permission mechanics and invalidation rules of the new key types, choose appropriate keys for personal versus service account use, and audit usage by account.

## Evidence and limitations

This is only a brief update announcement. Workspace API keys remain supported as a legacy option, and no details on quotas, billing, or security policies are provided.

[Source](https://claude.com/changelog/console-personal-and-service-account-keys)
