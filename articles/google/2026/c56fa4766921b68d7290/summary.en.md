---
article_id: c56fa4766921b68d7290
source_content_hash: aa62cb4f0a75346890cf77189b6c433e6d75d83f6cad6358df4237d65aee4b3c
source_summary_hash: 17414b38c142a1ab21a0b3179c988815c29bd7f1d06082ab9f1c91079905eef4
generated_at: '2026-12-16T12:53:47+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Encryption is enforced “in place”, preserving the file’s original URL.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:47+00:00'
  input_hash: d71bb3bba39602ceabba9df9a2a4331dc66cf62049fd1bcf71d8f8244ec5303d
---

# Google Workspace Beta Automatically Applies Client-Side Encryption by Policy

The blog introduced a Policy-Based Enforcement beta that let administrators automatically apply client-side encryption to sensitive files matching rules in the Workspace Rules Engine, replacing manual encrypted copies and deletion of unencrypted originals. Encryption occurred in place and preserved the original URL, covering supported Google, Microsoft Office, PDF, image, and other files in My Drive and shared drives. Users received notifications, while administrators could audit outcomes in SIT and receive KACLS issue alerts.

## Practical use

Security teams could integrate encryption into existing data-governance rules, protect sensitive files centrally, and monitor enforcement outcomes as a control for rigorous compliance requirements.

## Evidence and limitations

Access required beta allowlist enrollment and Assured Controls or Assured Controls Plus with Enterprise Plus. The feature was off by default and required application and configuration. Supporting ITAR, EAR, or HIPAA requirements does not guarantee compliance.

[Source](https://workspaceupdates.googleblog.com/2026/11/automatically-apply-client-side-encryption-to-confidential-Editors-and-Drive-files-now-available-in-Beta.html)
