---
article_id: c0f8c38d31aadbb58e3d
source_content_hash: fc00ebac3f0a030b66b85ba3c4927cbd1a574bda61bebcb18ddbea5404f930d9
source_summary_hash: 91f327e7184c5b078dcee8c628f0fdbf5059d55fde241019c6d6a17dbbb3b122
generated_at: '2026-11-16T11:34:23+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This setting applies to devices under both basic and advanced mobile
  management.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:23+00:00'
  input_hash: d6f7e64e2949b0d9527fed6e340aead979add0c362b27928f71f4df2128e7a87
---

# Google Workspace adds an admin control for Apple Writing Tools in iOS apps

The blog introduced an Admin console setting called “Allow Writing Tools for work data,” enabled by default. Disabling it removed the Apple Intelligence Writing Tools option when users selected text in participating Workspace iOS apps. The control applied to basic and advanced mobile management, included iPadOS and Gmail, Drive, Docs, Sheets, Slides, Meet, and Chat, and could take up to 24 hours to propagate.

## Practical use

Organizations can restrict in-app proofreading, rewriting, and summarization options according to work-data handling requirements and reduce potential conflicts with existing data loss prevention policies.

## Evidence and limitations

The Writing Tools described were part of Apple Intelligence in iOS 18.1 and later. The control had no end-user setting and covered only participating apps. Eligible editions at the time were Enterprise Standard/Plus, Education Standard/Plus, Frontline Standard, Enterprise Essentials Plus, and Cloud Identity Premium. The article did not quantify reductions in data leakage risk.

[Source](https://workspaceupdates.googleblog.com/2026/01/manage-apple-writing-tools-workspace-ios.html)
