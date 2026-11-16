---
article_id: 5702300db97485b20b6f
source_content_hash: 5fc4f0d35f25c6e059ddf4cc131b2fe7e395839f911529c3ba3a0086ce98f5a6
source_summary_hash: 702db272a6664d455713d0551592cbee9f31a796ba2b2ce673c27e4579d08099
generated_at: '2026-11-16T11:46:27+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This will provide an extra layer of protection around Document Object
  Model
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:27+00:00'
  input_hash: abd4f77ef4ae594d7354b7bf4310550483051219da87119e81523f1cc72b7aca
---

# Adding Trusted Types to Google Workspace

The blog describes using Trusted Types in Google Docs, Sheets, Slides, Forms, Sites, Jamboard, Drawings, Drive, and Calendar to add protection around DOM APIs. The enforcement mode requires third-party extensions to use typed objects instead of strings when assigning DOM API values, and adds a Trusted Types directive to the Content Security Policy. The post records a pause for some services in April 2023 and full rollout in August 2023.

## Practical use

Developers can inspect Chrome extensions that modify DOM APIs and prepare them by removing violating code, using a library, or creating a Trusted Types policy.

## Evidence and limitations

The post describes a client-side security mechanism and rollout process rather than independently measured security outcomes. It says accessibility devices are unchanged, while third-party extensions still require compliance checks.

[Source](https://workspaceupdates.googleblog.com/2023/02/trusted-types-in-google-workspace.html)
