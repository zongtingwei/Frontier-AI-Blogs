---
article_id: b2bc0ded55c788dd297c
source_content_hash: e5556ba00686d4a6a042832158cff57edd1a3bba36684653b8c03dfe129b5f2b
source_summary_hash: 5b7a9723481cf589752505f2dafe186d3eb9156617a5cd9752d31c5b407c1292
generated_at: '2026-11-16T11:27:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the Profiles of up to 500,000 Google+ accounts were potentially affected.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:17+00:00'
  input_hash: 9d5264ff7629860b1f59505495df075ce7c1d6537e86b0fb82059603f6bdda6c
---

# Project Strobe reviews third-party data access and announces the closure of consumer Google+

The blog described Project Strobe's review of third-party access to Google Account and Android data, announcing the closure of consumer Google+, separate permission prompts, restrictions on Gmail data uses, and tighter access to Android call logs, SMS, and contact interaction data. Google reported that a Google+ bug patched in March 2018 potentially affected up to 500,000 accounts and that up to 438 applications may have used the relevant API; it found no evidence of developer awareness or data misuse.

## Practical use

The article provides a case study in third-party API permission governance, including separate consent requests, use-based access restrictions, security assessments, and product retirement arrangements.

## Evidence and limitations

The impact estimate relied on logs from the two weeks before the patch, and specific affected users could not be confirmed. No evidence of misuse does not prove that no misuse occurred. The bug involved certain static, optional profile fields rather than posts, messages, or other data; Android permission restrictions had exceptions, and the consumer shutdown and enterprise continuation were plans at the time.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/project-strobe)
