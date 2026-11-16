---
article_id: 469a4460d7a69d14ef11
source_content_hash: 2b6f78c6958290fcdc843f47ec04bf7369314c575277bf83dda8edb16327bef3
source_summary_hash: 4fc83ebfd7e91affef1409e1cbb315fcaa738bfb73dad77623edc12e5ff1265c
generated_at: '2026-11-16T12:43:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the ID of the message that you can use in Gmail audit logs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:09+00:00'
  input_hash: b7bce6c3cc43a6e7d833cf782d88a694ca5b49ff7ec4d16ea5a96a0c1f109516
---

# Self-Diagnose ICS-Related Issues with Improved Google Calendar Audit Logs

The blog describes new fields added to Google Calendar audit logs for changes originating from third-party systems (such as Microsoft Exchange or IBM Notes), including the email sender's address, a message ID usable in Gmail audit logs, the sending system (e.g., Microsoft Exchange Server 2013), and the recipient. Admins can filter by Gmail ICS Parser in the API Kind field to see all third-party-originated changes.

## Practical use

Admins can independently investigate calendar changes from third-party systems in Admin console Reports > Calendar without relying on G Suite Support.

## Evidence and limitations

The feature is admins-only and applies to calendar changes sent via email with ICS attachments from third-party systems.

[Source](https://workspaceupdates.googleblog.com/2018/05/self-diagnose-ics-related-issues-with.html)
