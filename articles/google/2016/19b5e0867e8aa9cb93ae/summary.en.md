---
article_id: 19b5e0867e8aa9cb93ae
source_content_hash: a46e5e03cff86243838ead7f2c10d6d16dbb3f29330b06c514f19906a9364477
source_summary_hash: 8c86693946f21baca4004f9ed2f5e6cc3f990ccbfef87802dc084f839540c056
generated_at: '2026-11-16T12:53:43+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Starting today, we’re using SCIM 2.0 to make those processes simpler
  and quicker for admins
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:43+00:00'
  input_hash: 7e38fc87b89d02fb7a6bcc94401f6b40da8559cd222d13f666a7572d154b6401
---

# Automatically provision users with SCIM 2.0

Google introduced SCIM 2.0-based automated provisioning and deprovisioning for third-party applications such as Salesforce.com. After an administrator adds, modifies, or deletes a user in the Admin console, the corresponding third-party account is changed as well; administrators can view status and reports and set a delay before suspension and deletion after a Google account is deleted.

## Practical use

Organizations managing multiple SaaS accounts could reduce manual account changes and related human errors while retaining time to review or transfer data during deprovisioning.

## Evidence and limitations

At launch, support covered Salesforce.com and additional applications were planned, so exact coverage depended on the configuration available at that time. The post describes workflow capabilities but gives no synchronization latency, error-rate, or security-effect data.

[Source](https://workspaceupdates.googleblog.com/2016/07/automatically-provision-users-with-scim.html)
