---
article_id: a5ace5c758ecd829e415
source_content_hash: b3fcfa498bd91eda462fbce970d5752b42cfa5a4997727b06d752b410a86f401
source_summary_hash: 753a8023abbf5c04019b8a4b1da8d9eeff18208b3cfbf877a1ae9c125a673d57
generated_at: '2026-11-16T12:44:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: audits activities on iOS and Android devices managed by Google Mobile
  Management
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:30+00:00'
  input_hash: 322d7947c64cb219752f6aaab6831f15223e2dd32f979972d48542bf5876bbde
---

# Google Apps Launches Mobile Audit to Monitor Key Activities on Managed Devices

The blog describes Mobile Audit, a Google Apps feature that audits activities on iOS and Android devices managed by Google Mobile Management, including mobile application changes, operating system updates, and device settings changes. Admins can view audit events on the Reports page in the Admin console, filter them by event name, device ID, user name, or date and time, and set up alerts to be notified when certain activities occur. The blog cites an example where a lost device's audit trail—such as failed login attempts or a serial number change—lets an admin choose to block the device instead of just wiping it.

## Practical use

Helps admins investigate suspicious device activity from audit trails and choose appropriate responses like blocking versus wiping, plus configure automatic alerts.

## Evidence and limitations

Only users with Google Apps Unlimited licenses (excluding Google Apps for Education) will have their mobile events audited; content reflects a 2016 official launch on gradual rollout over several weeks.

[Source](https://workspaceupdates.googleblog.com/2016/05/monitor-key-activities-on-managed.html)
