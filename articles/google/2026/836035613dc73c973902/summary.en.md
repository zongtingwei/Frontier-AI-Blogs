---
article_id: 836035613dc73c973902
source_content_hash: 8ffc319c1785623dd963c5b9d2eea668367be613a5238ed7f86de95520692569
source_summary_hash: 4ead73cd55cba809e2d3524769ccbb44f092d5e6fffa5a8799fd4626edcc81dc
generated_at: '2026-11-16T11:09:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This feature does not collect or store any personally identifiable
  information (PII). Because occupancy detection processes data locally
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:59+00:00'
  input_hash: e363c86ab5e057c17aa99dd9bbbf5d6c69a539245e75d40aa42fa2454009fb41
---

# Occupancy Counting Now Available for Google Meet on Neat Room Hardware

This post announces that occupancy counting for Google Meet is now available on Android-based Neat room hardware, bringing the same capability previously found on ChromeOS devices. The feature measures how meeting rooms are used, helping organizations optimize real estate and room design, for example by identifying rooms avoided due to older video hardware. Admins can review occupancy data in the Google Admin console and optionally download it as a spreadsheet; the feature is off by default and can be enabled at domain, OU, or group level.

## Practical use

Useful for understanding privacy and deployment details: occupancy detection processes data locally on the device and does not collect or store personally identifiable information (PII); the camera LED indicator may stay off during counting depending on the hardware vendor; it applies to all Google Workspace customers with Google Meet on Neat AOSP hardware, with extended rollout starting July 6, 2026.

## Evidence and limitations

The post provides no accuracy metrics or per-model performance differences; LED behavior is device-specific and requires vendor documentation. This is an official feature description, not an independent evaluation.

[Source](https://workspaceupdates.googleblog.com/2026/07/occupancy-counting-now-available-for-Google-Meet-on-Neat-room-hardware.html)
