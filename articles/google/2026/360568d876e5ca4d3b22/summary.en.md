---
article_id: 360568d876e5ca4d3b22
source_content_hash: 0458a5c14886fe94c46cc8fbefa34a0d7092516c7eb169ccf91d70eed4654bab
source_summary_hash: c2bcaaa7f21321a3c32442b58387132cee7f624497666232dbedcaccdff33509
generated_at: '2026-11-16T11:09:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: admins can now configure both Access Management and Access Approvals
  policies together in a single unified rule
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:02+00:00'
  input_hash: 5577036d7f93273b420c43f048960434b9afcd95ff6a222b7c461703b77755be
---

# Configure Access Management and Access Approvals Policies Using Classification Labels with Rules in Assured Controls

The blog introduces Assured Controls rules in the Google Workspace Admin Console, letting admins configure Access Management and Access Approvals policies together in a single unified rule and target specific Google Drive files using classification labels, in addition to existing OU and group-based scoping; previously these policies could only be scoped at the user level. Example uses include combining with DLP so sensitive content auto-applies a label that triggers the rule, applying regional labels like EU or U.S. Restricted for multinational support scoping, and restricting support on labeled regulated files (such as CJIS / IRS 1075) to authorized individuals with explicit Access Approvals. Access Approvals rule-based enforcement requires Enterprise Plus or Frontline Plus with Assured Controls or Assured Controls Plus; Access Management rule-based enforcement requires Assured Controls Plus.

## Practical use

Admins can tier sovereign and compliance controls by file sensitivity—applying the strictest support restrictions to the most sensitive files while keeping rapid support workflows for general business data—and reference the DLP auto-labeling end-to-end pattern.

## Evidence and limitations

Covers only Google Drive files; requires specific high-tier editions and Assured Controls add-ons, so it is not available to standard-plan customers.

[Source](https://workspaceupdates.googleblog.com/2026/10/configure-access-management-and-access-Approvals-policies-using-classification-labels-with-rules-in-Assured-Controls.html)
