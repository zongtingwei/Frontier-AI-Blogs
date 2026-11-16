---
article_id: 6c6cfaa6e99f58c533dc
source_content_hash: d6d63e01a0dd5d3bf5eb3b2290841d2fbe1a14349e3a1d2b208e64c14ad015d3
source_summary_hash: b980b5af6bf97c8aeef10a95d78614303bfbf904bf20a267141ba3c0feb59f7f
generated_at: '2026-11-16T11:31:35+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This unified rule flow helps organizations elevate their security posture
  to proactively mitigate insider risks
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:37+00:00'
  input_hash: f6b1f8888ae5365f6c76ed13a9833c44fa77d695b5a1d57f344bb59cba0024a7
---

# Google Drive combines data sensitivity and sharing audiences in unified protection rules

The blog introduced unified Google Drive data protection rules, combining previously separate trust rules and DLP conditions to evaluate file sensitivity and sharing audiences within one rule. Administrators could identify content through classification labels or DLP conditions and restrict sharing by organizational unit, group, or domain, with three modes: block all external sharing, allow sharing only with specified audiences, or block sharing with specified audiences.

## Practical use

The feature could support content-sensitive sharing boundaries, such as restricting external sharing of sensitive files or allowing access only for designated departments and external domains.

## Evidence and limitations

The source described configuration capabilities without measured reductions in insider risk or data exfiltration. Administrators needed to select Google Drive and “block sharing” in data protection rules, with no user settings; announced eligibility covered Enterprise Standard/Plus, Education Standard/Plus, Enterprise Essentials, and Frontline Standard/Plus. A gradual rollout was scheduled from September 14, 2026, with up to 15 days for visibility.

[Source](https://workspaceupdates.googleblog.com/2026/09/set-up-sharing-boundaries-for-google-Drive-with-unified-data-protection-rules.html)
