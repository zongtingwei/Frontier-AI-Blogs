---
article_id: 373768f2e6dd58b1efe0
source_content_hash: e1f823e689182d4a04084e4413a905e4a8a0071c1d36f852776bafb3bc31c287
source_summary_hash: e235a49077325cf3133794e06770b0bdf83648a5a3cef0ab6f84ade82f321513
generated_at: '2026-11-16T12:50:50+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Now you can also control access to projects that request the following
  scopes
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:50+00:00'
  input_hash: a22bbc08d885e4fb8de713f9269914cf89f77b8d9e984714a9508e26fc0b723d
---

# More control over which Apps Script projects can run in an organization

The blog introduces two additional controls in the G Suite API permissions settings in the Admin console. Administrators could restrict projects requesting high-risk Apps Script Runtime scopes such as UrlFetch and Container UI, and projects requesting Apps Script API scopes such as managing projects and deployments, while allowing approved connected apps through whitelisting.

## Practical use

Organizations could use these controls to narrow access to high-risk permissions for Apps Script projects, App Maker apps, add-ons, and related cloud projects, reducing the scope in which unapproved projects could run.

## Evidence and limitations

The settings govern projects requesting specified OAuth scopes and do not amount to blocking every script. The feature was for administrators, and the original provided no default-policy details or measured security effect.

[Source](https://workspaceupdates.googleblog.com/2018/08/apps-script-projects.html)
