---
article_id: c465afed73b9cdd7ed13
source_content_hash: bc0aa02750661a6edfe3946eeb40421cf53c54da60a0402f6baadbf364105ae7
source_summary_hash: b0a1b1f3f776932d5c932c085fd83a3270d3d578c4bf38f6b1fdea216670c835
generated_at: '2026-11-16T12:52:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we'll now pull data from one centralized, reliable source
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:52:48+00:00'
  input_hash: ca479f625ad273ae800de6fa1477c9fb0436b4f61a6baf09cbfe3209d0e9cda6
---

# More Detailed Active User Metrics in the Admin Console

The blog announced changes to how active users were calculated for Gmail, Calendar, Hangouts Chat, and Hangouts Meet in G Suite. Previously data came from multiple sources, causing discrepancies between tools like Work Insights and the Admin console Reports; data would now come from one centralized source based on direct user interaction logs. Admins could filter app usage in the console's Reports section by 1, 7, or 30 days.

## Practical use

Admins get more accurate and consistent app usage data for analyzing usage across their domain and assessing organizational needs; the updated metrics also appear in the Admin SDK Reports API and BigQuery exports for developer integration.

## Evidence and limitations

Admins only; end users need no action. Description is from the June 2019 blog; product names like Hangouts Chat/Meet reflect that era.

[Source](https://workspaceupdates.googleblog.com/2019/06/updated-active-user-metrics.html)
