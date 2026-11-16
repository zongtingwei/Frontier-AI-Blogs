---
article_id: d75a0405796910c08972
source_content_hash: 94f2d95d048861da576bf45e9475d73372ce95abbec67d3180d88d43b2b52a48
source_summary_hash: a03482a1ef0c6af021c5c877d236c1fb2d6dc56767e6293a9478497a6d097b42
generated_at: '2026-11-16T11:35:34+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Thresholds are applied cumulatively across user actions, not on a per-activity
  basis.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:38+00:00'
  input_hash: a1449aab934c465d1fc739aa48e2c10859fe79fa80f48ef4fbf37153c4aea045
---

# Google Workspace merges reporting rules into activity rules

The blog introduced the merger of reporting rules and activity rules, with existing reporting rules automatically converted and the Admin console adopting the Activity rules label. Editions retaining full activity-rule functionality gained rules without thresholds, with thresholds calculated cumulatively across user actions; some business and education editions gained notification-frequency controls and more descriptive alerts without thresholds or rule actions, while administrators with Reports privileges automatically received activity-rule viewing and management privileges.

## Practical use

Helps administrators review permissions, alert frequency, and edition differences after migration, configure rules that trigger whenever an event occurs, or reduce repeated notifications.

## Evidence and limitations

Capabilities differed by edition: Business Starter, Standard, and Plus; Education Fundamentals and Standard; and Enterprise Essentials did not support thresholds or rule actions. The body included Chrome Enterprise Premium among customers retaining full functionality, but the final availability list omitted it; the post described the change as already available and provided no evaluation of alert effectiveness.

[Source](https://workspaceupdates.googleblog.com/2025/09/reporting-rules-are-now-activity-rules.html)
