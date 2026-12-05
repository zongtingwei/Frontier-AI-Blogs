---
article_id: 0c0cc3fbc6d8b474cafa
source_content_hash: 27089762f5b579f85816fa52ec7749859b4fb428ecf37db5e2300ae90f6c71c3
source_summary_hash: d8b126e79ebd2b830b28fa606f0ce53f193be6a5db6a486bbb723c7d0985c887
generated_at: '2026-12-05T00:43:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: use a file's details, Microsoft sensitivity label, or content to allow
  or deny it before
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-12-05T00:44:49+00:00'
  input_hash: dbce16975def7075dc34a6d6f939d32b71e97a5adb79e90f462e2c694d724b22
---

# Inference hooks can now check uploaded files

Claude.ai inference hooks can now inspect files uploaded in chats and classic Projects. For Enterprise organizations, endpoints can allow or deny a file based on its details, Microsoft sensitivity label, or content, before Claude stores it. File checking is a beta feature available only to Claude Enterprise, off by default, and enabled by an Owner in the Inference hooks section of organization settings.

## Practical use

Helps enterprise admins understand how to configure inbound review of uploaded files, blocking non-compliant files before storage; the setting is found at Organization settings > Data and privacy > Inference hooks.

## Evidence and limitations

The feature was in beta, available only on Claude Enterprise and disabled by default. The post is a changelog entry with no configuration details or test results; official docs are needed for specifics.

[Source](https://claude.com/changelog/inference-hooks-check-uploaded-files)
