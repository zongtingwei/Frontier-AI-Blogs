---
article_id: d41d52e3e1ddaef9ea8f
source_content_hash: 9e4cb355a4c35ee0feb641b56d1f95cd663906da12dac0820fd7fad10260b1e7
source_summary_hash: 9c83d90cd21ae4a15344f98d5d14a3891f0a90aa5211b0e28072e58d0a0cad07
generated_at: '2026-11-16T12:41:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: how many files in your organization contain sensitive information
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:26+00:00'
  input_hash: 85151249aa176bf294cc49f79623acc2c9f8b2d7afc55914524666be9fd97e66
---

# Introducing Data Protection Insights Reports

The blog introduced data protection insights reports, generated periodically, showing how many files in an organization contain sensitive information (e.g., credit card numbers, social security numbers), how many sensitive files have been shared externally, and the types of sensitive content. Reports are generated proactively without requiring DLP rules in the Admin console and can be turned off under Admin console > Data Protection > Data protection insights.

## Practical use

Helps admins assess sensitive data in their organization: new DLP users can identify content types to prioritize for DLP policies, while existing users can find data types not yet covered. Reports are accessible only to super admins and admins with the View DLP rule privilege.

## Evidence and limitations

A launch note; extended rollout began October 21, 2020, and the feature is not available to Essentials, Business Starter, G Suite Education, Nonprofits, or Basic customers; full DLP policy enforcement requires Enterprise Standard and above.

[Source](https://workspaceupdates.googleblog.com/2020/10/data-protection-dlp-reports.html)
