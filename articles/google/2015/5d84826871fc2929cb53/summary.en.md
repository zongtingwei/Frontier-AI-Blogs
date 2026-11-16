---
article_id: 5d84826871fc2929cb53
source_content_hash: 7916166e32ac0fac5ef7e989a33f4246e6ef4038eb8fe0b5c8e6e2c4823676f2
source_summary_hash: 28734815fd41484a19dba311b545aece7ac53764cbd97bdbebf847acef7e2ba3
generated_at: '2026-11-16T12:53:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: preventing the renaming of most file type extensions to circumvent
  attachment policies
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:50+00:00'
  input_hash: 22884f839d0ea314cf183cb1e0b153354238dfd7e02ae96cec40b82018188efb
---

# Email Security and Compliance Improvements: Attachment Scanning and File Type Detection

The blog announced two Google Apps email compliance policy improvements. Attachment scanning: content compliance and objectionable content settings, which previously scanned only email bodies and text attachments, now also scan content inside common attachment types such as documents, presentations, and spreadsheets from various productivity suites. File type detection: the attachment compliance setting, which previously relied solely on file extensions, now scans and identifies the actual file type, preventing the renaming of most file extensions to circumvent policies.

## Practical use

Helps admins understand the expanded scanning scope of email security policies and configure content compliance, objectionable content, and attachment compliance rules to prevent extension-based evasion.

## Evidence and limitations

A 2015 announcement; the list of "common attachment types" is not enumerated, and no details of the detection mechanism are provided beyond the console policy behavior.

[Source](https://workspaceupdates.googleblog.com/2015/07/better-email-security-and-compliance.html)
