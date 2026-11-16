---
article_id: 86b46a1f6b86f66389ab
source_content_hash: 1b2a1b0f425e893c0a9af22790bb4076cc6f0cdc47a0b8de89e886d19858c7b8
source_summary_hash: 64e7c63284b9d3c6acfeb9245ce57a73468cc7f42adfce4f8faf4001772b3cc4
generated_at: '2026-11-16T12:42:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Create Activity Rules, which are automated rules based on log events
  within the security center investigation tool.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:07+00:00'
  input_hash: b95c54c11f368ca12f23f14535cac3fc58c972cd01a24cce0d81c0efb3595bf1
---

# G Suite Security Center Adds Activity Rules for Automated Actions and Alerts

The blog announces Activity Rules in the G Suite security center: admins can create automated rules based on any log event query in the investigation tool, which trigger alerts or perform remediation actions automatically. Rules support a monitor mode for testing (actions not executed and no alerts sent, but logs still recorded), and detailed audit log entries show when rules triggered, what actions were taken, and what entities were affected. Rules appear in the Admin console Security rules list, and rule-based alerts can be investigated in the alert center. The feature is ON by default, rolling out gradually starting October 29, 2019, and available only to Enterprise, Enterprise for Education, and Cloud Identity Premium editions.

## Practical use

Admins can use this to learn how to automate security detection and remediation via log-event rules, reduce manual effort, and assess rule effectiveness in monitor mode before activation.

## Evidence and limitations

Admins only; the security center is available only to G Suite Enterprise, G Suite Enterprise for Education, and Cloud Identity Premium, not Basic, Business, or other editions; information reflects the official blog as of the 2019 launch.

[Source](https://workspaceupdates.googleblog.com/2019/10/activity-rules-security-center-investigation-tool.html)
