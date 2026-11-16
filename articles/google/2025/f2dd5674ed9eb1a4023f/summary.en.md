---
article_id: f2dd5674ed9eb1a4023f
source_content_hash: 7fa01f43b6b22a0f3518e1f6a774112dbc2b8eb5e991ae26b7afea56f97c9d77
source_summary_hash: 14c19d36692ca098d33ad37922f787f85a044bff2be7e0a2bb42aa663d5bf401
generated_at: '2026-11-16T11:37:14+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the green room uses your laptop’s microphone to detect an ultrasound
  signal from the conference room hardware
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:37:14+00:00'
  input_hash: d5f2d26345d449720ee0532b7d9b0806c2afda57016ac518dedae8960c740fcf
---

# Google Meet uses ultrasonic proximity detection for automatic room check-in

The blog described Meet using ultrasonic signals from conference room hardware, detected by a laptop microphone in the pre-join screen, to identify the room and highlight the Companion mode entry point. Joining through that entry point enabled automatic check-in to the corresponding room to reduce steps and audio feedback; users with dynamic tiles enabled would also be prompted to use Face Match to display their names. Proximity detection was enabled by default at the time and could be disabled per device.

## Practical use

For attendees bringing laptops into conference rooms, it could guide entry through Companion mode and reduce the steps required to select a room and check in manually.

## Evidence and limitations

Support was limited to Meet on the web in Chrome, with detection restricted to the pre-join screen and a brief period after entering Companion mode. Detection did not operate on the g.co/present or g.co/companion pages themselves. Only certified peripherals had been officially verified, with no performance guarantee for others. Manual check-in remained available if automatic check-in failed, and the post provided no detection accuracy measurements.

[Source](https://workspaceupdates.googleblog.com/2025/08/automatic-room-check-in-in-google-meet.html)
