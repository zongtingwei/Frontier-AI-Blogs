---
article_id: db0753ae6e65ed2c64ef
source_content_hash: c64b0a6455f245ec5b85df2ca5bfe51bd57cbb3d3f51d498799b97db553e19dc
source_summary_hash: d91e14c18e598b6162f2433499a3195303283ebfa92bf875ac2291621006de8c
generated_at: '2026-11-16T07:19:14+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Gemini automatically detects the intent to schedule a meeting, and
  underlines the relevant text.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:20:20+00:00'
  input_hash: 8275b8a577d62373ac99fa73b04f01189f94f75079c9c21166093394783ae819
---

# Google Chat uses Gemini to schedule meetings directly from conversations

The blog describes how Gemini detects explicit requests to schedule new meetings in Google Chat conversations with up to five people and underlines the relevant text. Hovering opens a card that suggests up to three times based on Google Calendar availability, flags conflicts, fills in participants from the conversation, and generates an editable meeting title. Selecting a time and clicking Schedule creates the meeting and posts a confirmation in the conversation; users can configure further details in Calendar.

## Practical use

This shows how meeting discussions in chat can become calendar events, reducing the steps needed to check availability manually, enter participants, and switch apps.

## Evidence and limitations

At launch, support was limited to direct messages and group chats with up to five people in the English-language web interface, required smart features and personalization to be enabled, and was restricted to specified Workspace editions or the AI Ultra Access add-on. The blog provided no measured data on intent-detection accuracy or time savings; the phased rollout began on November 9, 2026, and availability could take more than 15 days.

[Source](https://workspaceupdates.googleblog.com/2026/11/schedule-meetings-in-single-click-from-conversations-in-Google-Chat.html)
