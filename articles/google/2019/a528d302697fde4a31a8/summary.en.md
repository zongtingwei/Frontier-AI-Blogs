---
article_id: a528d302697fde4a31a8
source_content_hash: c42925bdb37b6020de0b985a2cf6e092edd933b4cd3592c07f0f203622974862
source_summary_hash: 3574766b046ff94f76477d576f06d44a9c3f12ef3deff29e53c44d62d67a9c40
generated_at: '2026-11-16T12:50:35+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Security sandbox for Gmail (beta) detects the presence of previously
  unknown malware
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:35+00:00'
  input_hash: a9d2542470a5ff7c0c35d6cc209b45da2d0e33791ba50ccd160dacecf74c36a1
---

# Gmail Security Sandbox Beta: Deep Malware Scanning for Attachments

The blog introduced Security Sandbox for Gmail beta, which virtually executed attachments in an isolated environment before delivery and analyzed their operating-system side effects to detect previously unknown malware, embedded scripts, and zero-day threats. Administrators could configure deep-scanning and quarantine rules by organizational unit; detected malware went to spam by default or could be quarantined, with reporting available in the G Suite Security Center. Affected messages could be delayed by several minutes while scanning completed.

## Practical use

Useful for administrators who needed pre-delivery inspection beyond conventional detection for messages containing macros, JavaScript, or other potentially sophisticated malicious behavior.

## Evidence and limitations

This was a beta feature at the time, off by default and available only to G Suite Enterprise and G Suite Enterprise for Education. The article provided no quantitative results for detection rate, false positives, scan-time distribution, or delivery impact.

[Source](https://workspaceupdates.googleblog.com/2019/04/gmail-security-sandbox-advanced-malware-protection.html)
