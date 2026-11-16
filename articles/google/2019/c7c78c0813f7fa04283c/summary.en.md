---
article_id: c7c78c0813f7fa04283c
source_content_hash: ff0d94a418d30aa5353b32074f3fed9deef400160b8dcc4fdedb62faa031a406
source_summary_hash: 00c920fd4ca455eba39f6e881d33cf5c229489f6449e0b58670d877a638d21a2
generated_at: '2026-11-16T11:27:05+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the number of apps with access to this sensitive information has decreased
  by more than 98 percent.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:06+00:00'
  input_hash: 0c604f09077a5e1383c8fecf897734eb6744d0d58b456274156c31053a0260e8
---

# Project Strobe Tightens Data Access Rules for Chrome Extensions and the Drive API

The blog described new Project Strobe policies: Chrome extensions would have to select the permissions accessing the least data necessary to implement their features, and more extensions handling user content or personal communications would need privacy policies, with implementation planned for that summer. Drive API changes planned for early the following year would restrict third-party access to specific files and verify public apps needing broader access, such as backup services; Google also reported that earlier Android SMS and Call Log permission changes had reduced the number of apps with access to that information by more than 98%.

## Practical use

Provides historical examples for extension permission reviews, privacy disclosures, and file-level authorization design, helping distinguish least-privilege requirements from verification for broader access.

## Evidence and limitations

The 98% figure described a reduction in the number of apps with access to sensitive information, not a reduction in breaches or attacks. The new policies were still pending implementation, and this article does not represent current rules or an independent evaluation of effectiveness.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/update-project-strobe-new-policies-chrome-and-drive)
