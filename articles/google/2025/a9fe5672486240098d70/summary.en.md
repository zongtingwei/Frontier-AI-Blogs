---
article_id: a9fe5672486240098d70
source_content_hash: 9190564d91842f2451cab66fadc5bb0ceb6878e8b10a3c50e2e11ac4ee502625
source_summary_hash: bfcd71c370abf6e252d12188eba463c7fbc4f1d3d3c182b6cfbd1dbb8aabbf80
generated_at: '2026-11-16T11:34:59+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we are moving audit logs for certain settings from
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:02+00:00'
  input_hash: 1d7f251d2a7352591c9c7eb7def3e6b6caf71d8968c1f994f5caa983f7e58912
---

# Selected Google Meet hardware audit logs move to Application Setting events

The blog announced that audit logs for Google Meet hardware release channel, display power saving, home screen, phone calling, and alert recipient settings would move from the legacy Chromebox device-setting-change event to Change, Create, or Delete Application Setting events. The transition would begin on August 7, 2025, with events recorded in both locations temporarily; from August 28, these logs would no longer appear under the legacy event.

## Practical use

Provides event names and transition dates for administrators updating audit queries, event filters, and monitoring rules, including handling duplicate records during the transition.

## Evidence and limitations

The scope covered only the five listed settings and applied to all Google Workspace customers with Meet hardware devices. Changes were automatic and required no end-user action. The source did not explain migration of other settings’ logs or historical logs.

[Source](https://workspaceupdates.googleblog.com/2025/07/audit-log-changes-for-select-google.html)
