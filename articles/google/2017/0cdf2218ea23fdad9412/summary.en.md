---
article_id: 0cdf2218ea23fdad9412
source_content_hash: fc9b32e3c0fd11892580d5b148a4e362114641a2b25fd14d10aab8ffc29d332c
source_summary_hash: c6c37b56f391ad3f640db1f79efedbe8b76850ef811468a86030f54e11ffead3
generated_at: '2026-11-16T12:53:17+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: may affect customers who operate systems with custom certificate trust
  stores
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:17+00:00'
  input_hash: b3d4b780e52d19941ca8b880f009f214bc32530238e26fac9f802482360c24c4
---

# Google Cloud Services Will Switch Certificate Authorities

The blog announced that Google Cloud services would gradually begin using a different Certificate Authority. Because common Android, Chrome OS, Windows, macOS, and iOS systems and browsers already trusted the CA, most G Suite customers were expected to see no impact. Systems using custom certificate trust stores could be affected if they were not updated; rollout was scheduled to begin no earlier than June 12, 2017 and continue over the following months.

## Practical use

Administrators could review custom certificate trust stores, verify that systems trusted the new CA, and follow the recommended actions in the Google Cloud Platform post.

## Evidence and limitations

The expectation that most customers would be unaffected was an official projection rather than an environment-by-environment verification. The date could change, so administrators were told to monitor the release calendar.

[Source](https://workspaceupdates.googleblog.com/2017/06/google-cloud-services-are-switching.html)
