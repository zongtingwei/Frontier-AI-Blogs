---
article_id: 0ec29d47cfdd4b53053c
source_content_hash: 035ea9c46da785b33a7ca2505e0bb49f6c19d137aed834b5171d061bf63abdac
source_summary_hash: bc811dceeb3f121566979d590f9db479e4d89e2d638f80a7006d310dff2666d4
generated_at: '2026-11-16T12:53:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: First, we are shifting the definition of the metrics shown to reflect
  the change in file activity
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:28+00:00'
  input_hash: 6af39e54e77d72fb0f482a56ada25d553f46b0a2d55910da71e1ada84ab2badd
---

# Google Drive Admin Reports Shift to Activity Metrics and Sharing Visibility

The blog describes changes to G Suite Admin console reporting for Google Drive. Metrics now reflect file activity, such as Google Documents added, instead of absolute ownership counts, affecting dashboards and metrics that report on Drive files. Sharing reports also show whether files were shared outside the domain or internally, and metrics previously available only through the Admin SDK Reports API are now shown in the Admin console.

## Practical use

Admins can use more recent activity and sharing-scope information to review Drive usage, identify external sharing, and inspect reports in one place.

## Evidence and limitations

This was a historical product update for all G Suite editions and admins only. The blog gives no metric values and does not describe auditing capabilities beyond the reports.

[Source](https://workspaceupdates.googleblog.com/2017/10/google-drive-reporting-will-show.html)
