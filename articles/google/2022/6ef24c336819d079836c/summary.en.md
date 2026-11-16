---
article_id: 6ef24c336819d079836c
source_content_hash: 97b41947a249d259d2c327783c9f19bd3abf4deae3546814d5d7cfdac910da9d
source_summary_hash: 23bb3252856a3961aae2ca63fe7df332e07a492e24a8d34cb590fd2bb035e523
generated_at: '2026-11-16T11:46:29+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Google Voice shows a “suspected spam caller” label on all calls
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:29+00:00'
  input_hash: 11b56f36bcb28567950ed55a27567e3d7dbdd229a7e328beac8ee4025054965e
---

# Automatic Labels for Suspected Spam Calls in Google Voice

Google Voice uses the artificial intelligence that identifies spam calls across Google’s calling ecosystem to show a “suspected spam caller” label on the incoming call screen and in call history. Users can confirm a suspected spam call, sending future calls from that number directly to voicemail and placing history entries in the spam folder, or mark it as not spam so the label is no longer shown for that number. The feature was gradually rolling out to all customers.

## Practical use

Users can screen suspicious calls before answering and influence later handling by confirming or correcting the label; administrators do not need to configure the feature.

## Evidence and limitations

The label reflects Google’s determination, and the source provides no accuracy or false-positive metrics. Behavior differs when spam filtering is enabled: calls Google identifies as spam are automatically sent to voicemail. The announcement described a gradual rollout of up to 15 days.

[Source](https://workspaceupdates.googleblog.com/2022/12/google-voice-enhanced-spam-protection.html)
