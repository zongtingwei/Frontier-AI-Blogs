---
article_id: 1da7d7cc61cafc64eccf
source_content_hash: b719fa1f0c35c7e75bc77415f183bbc9392c81205b6e0387b8f911c58adbf410
source_summary_hash: 3cd1c9d3e099630760592e65d3e769d4f88b85e2d61b09de2382ecbe555b0052
generated_at: '2026-11-16T12:53:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: turning off Meet hardware displays when they're not in use
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:29+00:00'
  input_hash: 5ee6b3402e390f930414d9ec3813d3cd3821d67281a307cbf91b0411c50b0699
---

# Google Meet hardware adds HDMI power-saving setting: displays turn off automatically when idle

The blog introduces a new Admin console setting that enables power-saving signaling over HDMI from Google Meet hardware. When enabled, compatible displays turn off automatically after 10 minutes of inactivity and turn back on 10 minutes before a scheduled meeting or when a user interacts with the touch panel controller. The feature is OFF by default and admins can enable it at the organizational unit (OU) level.

## Practical use

Helps admins reduce power waste from displays left on indefinitely in conference rooms and lobbies, and extends display lifespan; HDMI-CEC support or firmware updates may be required first.

## Evidence and limitations

Only works with compatible displays; admins may need to enable HDMI-CEC or change advanced settings, and there is no end-user setting. The information reflects the status described in the April 2020 official blog.

[Source](https://workspaceupdates.googleblog.com/2020/04/save-power-by-automatically-turning-off.html)
