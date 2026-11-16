---
article_id: 11ddabd4d4a03cc4ad52
source_content_hash: 50f94e8a457d897bb71b9d6979ebd69fbf608c1288c1dfd429fdc0ed0f189371
source_summary_hash: 3d48a050eeec8d9d8e7bdf57014a0bfd24affa507b829c21b2657a86073319fd
generated_at: '2026-11-16T11:38:15+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: With DLP capabilities in Gmail, organizations can identify, monitor,
  and control the sharing of sensitive data.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:15+00:00'
  input_hash: 75d060241011ea2989ecd8be6466a152a2553d842a4bb00af5901b1371bb19a5
---

# Gmail data loss prevention becomes generally available

The blog announced general availability of Gmail data loss prevention (DLP), using rules to identify, monitor, and control outbound sharing of sensitive data across message bodies, attachments, headers, and subject lines. Administrators could configure rules by domain, organizational unit, or group, extend existing Drive and Chat rules to Gmail, and review related events. Google recommended validating new rules in “Audit only” mode before enabling blocking or warnings as needed.

## Practical use

It provides administrators with configuration guidance for sensitive email data controls and a deployment sequence that validates rules through auditing before enforcing restrictions.

## Evidence and limitations

The source reported no detection accuracy or measured reduction in data leaks; scanning could be synchronous or asynchronous. Availability at the time covered Enterprise Standard/Plus, the listed Education editions and Teaching & Learning add-on, Frontline Standard, and Cloud Identity Premium.

[Source](https://workspaceupdates.googleblog.com/2025/02/gmail-data-loss-prevention-general-availability.html)
