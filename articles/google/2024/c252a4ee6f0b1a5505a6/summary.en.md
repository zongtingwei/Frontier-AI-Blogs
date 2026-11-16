---
article_id: c252a4ee6f0b1a5505a6
source_content_hash: 1a5a4fa0aabedcdd01f4321917a4f960f09d94ae4b0f021c1ad76c4bfa2e3e28
source_summary_hash: 5630e48de8b37351b3140f232b8100003f6a1e16043838580eed87d3b6b40376
generated_at: '2026-11-16T11:42:43+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Google Workspace Admins can now configure a number of App Access Control
  (AAC) policies at the Organizational Unit (OU) level
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:43+00:00'
  input_hash: 260fdbeb12aa39a05201e14794dcdcd87141ec4679fa9a99f36901c400b34d43
---

# Selected App Access Controls Can Be Applied by Organizational Unit

Google Workspace administrators can now configure selected App Access Control policies at the organizational-unit level, whereas the settings previously applied only at the domain level. The supported controls cover behavior for unconfigured third-party apps, whether internal apps may access restricted Workspace APIs, and custom messages shown when blocked apps cannot be accessed. For education editions, the setting for user requests to access unconfigured apps can also be configured by OU.

## Practical use

Administrators can apply more specific third-party and internal app access policies to different organizational units, avoiding unnecessarily broad domain-wide settings and supporting OU-level handling of unconfigured-app requests in education environments.

## Evidence and limitations

The update covers only the AAC policies listed in the post and does not imply that every access-control setting is OU-scoped. It was gradually rolled out to all Workspace customers, and the post reports no independent security or false-blocking evaluation.

[Source](https://workspaceupdates.googleblog.com/2024/03/organizational-unit-level-app-access-controls.html)
