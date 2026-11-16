---
article_id: 500403611e9e1e18f51a
source_content_hash: fa00f70e955a3a2f6b5e32f39bdf142a6dbb15b60f97cd0d1257d086fdcfa063
source_summary_hash: 054c732f2887c4f39f7eda27242fdd66dba95e7250ae62d1d9c55ce6b38e7ddf
generated_at: '2026-11-16T11:32:22+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Existing configurations will be inherited by the new standalone settings.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:32:23+00:00'
  input_hash: 68f1c76e618a71723dc8cd403491945b43c05f490a7e96b4a3b64253f2f42c9d
---

# Gemini Enterprise controls move to the Generative AI section of Workspace administration

The blog introduced a standalone Gemini Enterprise settings page under Generative AI in the Workspace Admin console. The corresponding settings card in the Google Cloud Platform app would redirect there, preserving existing configurations; the update unified the service switch across Enterprise editions while retaining license-dependent controls over Workspace data access, and was reported as available to Workspace customers with Gemini Enterprise licenses.

## Practical use

It helps administrators locate service switches and data-sharing settings and check that existing organizational policies carry over after the navigation change.

## Evidence and limitations

Users need an active license and an administrator-enabled service, with no separate end-user setting. Edition-specific features such as sharing rules were described as a future direction, not as launched capabilities, and the source provides no testing of data-protection outcomes.

[Source](https://workspaceupdates.googleblog.com/2026/04/streamlining-admin-controls-for-gemini-enterprise-in-the-Google-Workspace-Admin-console.html)
