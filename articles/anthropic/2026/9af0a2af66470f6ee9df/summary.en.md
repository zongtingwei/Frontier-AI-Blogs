---
article_id: 9af0a2af66470f6ee9df
source_content_hash: 83af63a0d2290ad9e5774d4a2c2eb2590fef350e00c782a16453aff1a7ff9f9c
source_summary_hash: 8035baa7463489ac69c8e39970f3174347d0f3e3d5fdcb1d94ecb24ce5389d79
generated_at: '2026-12-04T12:16:00+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: There's no sandbox between Claude and a member's apps, and what's on
  screen
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:01+00:00'
  input_hash: 37a2442c092eaf2b106e45cac8b44f1ee39e66959e38d19173e05a92ccbf24f0
---

# Computer Use in Beta for Team and Enterprise

The blog reports that Team and Enterprise organizations could gradually enable Computer Use, allowing Claude to take screenshots and work in member-approved apps in Claude Desktop on Mac or Windows. The beta works only in the new Claude experience with Chat and Cowork unified enabled, not in Claude Code or tasks started through the separate Cowork option. It is off by default, and Owners and Primary Owners can toggle it and change App access lists that block or allow apps.

## Practical use

This provides a basis for assessing the authorization scope of desktop automation and for reviewing app lists, file risks, and the delay before access is revoked before enabling it.

## Evidence and limitations

There is no sandbox between Claude and member apps, and on-screen content could lead to unintended actions. Through approved apps, Claude can open, change, or delete files outside connected folders; folder limits and Read only do not apply. The lists have gaps, and turning the feature off or changing lists can take about an hour or longer, with existing access retained until then. It is unavailable to some organizations, including those with HIPAA-ready configuration, Zero Data Retention for Claude Code, customer-managed encryption keys, or FERPA or K-12 settings.

[Source](https://claude.com/changelog/computer-use-beta-team-enterprise)
