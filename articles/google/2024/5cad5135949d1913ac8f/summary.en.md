---
article_id: 5cad5135949d1913ac8f
source_content_hash: 0104311db2357ad45b7177adec7a0a5abe4b85d997d6064f8e408afb66914de7
source_summary_hash: 7aa20496010dd9b3d532223a9ecc444f8cecc6f1c89f418a3998f921242ac78d
generated_at: '2026-11-16T11:52:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the Admin console will create a completely new record with a new device
  ID
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:43+00:00'
  input_hash: 219b91090fcb0a5a7859cd839ff2a9511348d124216d64bb1466f0e2a763abb1
---

# Clearer re-enrollment for Google Meet hardware devices

The blog announces that starting July 17, 2024, if a Google Meet hardware device is re-enrolled without first being deprovisioned, the Admin console will create a completely new record with a new device ID. The old record will remain and must be deprovisioned to free up its license; settings from the old record will not carry over automatically.

## Practical use

Helps Meet hardware administrators understand the record behavior after re-enrollment, so they can plan for the additional record and deprovision the old record in time to release its license.

## Evidence and limitations

Applies to all Google Workspace customers with Meet Hardware devices, with gradual rollout (up to 15 days for feature visibility); no end user impact or action required.

[Source](https://workspaceupdates.googleblog.com/2024/07/google-meet-hardware-clearer-re-enrollment.html)
