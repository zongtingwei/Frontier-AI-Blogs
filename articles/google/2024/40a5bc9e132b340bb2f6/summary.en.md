---
article_id: 40a5bc9e132b340bb2f6
source_content_hash: 178f2a690feb2c253f251e156e1ecd8f557e88aa1b26a11a4057dab8c8777008
source_summary_hash: a74f3f7d1b4c1ecc696c558fe1d8d749aeb14fb88729030284b5a0d28e39e565
generated_at: '2026-11-16T11:39:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: To ensure a birthday is never missed, we’re introducing the ability
  to create and modify birthday events in Google Calendar on Android devices
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:39+00:00'
  input_hash: 13fa282beb3dc3e6e9f10c456dfbfadfe48bc77e4b9cfc5fc03335d3b3101bbd
---

# Google Calendar Supports Direct Birthday Events

Google Calendar now lets users create and modify birthday events directly on Android, addressing the previous limitation that birthdays were imported from Google Contacts but could not be created in Calendar. In the Calendar API, developers can use the eventType “birthday,” and Events.list and Events.watch support the birthday event filter. Birthday events support only a subset of event properties, while web and iOS support were planned for the future.

## Practical use

Useful for maintaining birthday reminders directly in Calendar and for developers who need to identify, list, or watch birthday events in integrations.

## Evidence and limitations

Birthday events do not support every event property, so API clients must avoid unsupported fields. The post describes initial mobile availability on Android; web and iOS support was not yet available at that time.

[Source](https://workspaceupdates.googleblog.com/2024/09/create-birthdays-in-google-calendar.html)
