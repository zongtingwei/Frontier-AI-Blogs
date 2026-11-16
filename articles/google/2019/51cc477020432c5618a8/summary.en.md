---
article_id: 51cc477020432c5618a8
source_content_hash: f1e29642a66e80e48adfba68a0ee7e845b5e94060f21faa30148dd15f714ee03
source_summary_hash: cacfa7aaa6887dccd32cde63703f5a7ea1385de2d93fef8759ec99121b8f1aa4
generated_at: '2026-11-16T12:48:53+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: restrict the use of codes to the same device or network that they were
  generated on
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:53+00:00'
  input_hash: 368b9385cc75a352efb82963df1299590c173d24abe858e392590f205cab0271
---

# Security Codes Add a Same-Device-or-Network Restriction Option

The blog introduces a restricted security-code mode that lets administrators require codes to be used only on the device or local network where they were generated, reducing some potential vulnerabilities while preserving an option for remote servers or virtual machines. Administrators can choose among three security-code policies in Advanced security settings, and existing user settings do not change automatically.

## Practical use

Organizations can support legacy platforms that do not directly support security keys while limiting code use across devices or networks.

## Evidence and limitations

The blog defines security codes as one-time login codes and says the new option is off by default and customizable by domain, organizational unit, or group. It provides no measured reduction in vulnerabilities or other security outcomes.

[Source](https://workspaceupdates.googleblog.com/2019/12/make-security-codes-more-secure-restrict.html)
