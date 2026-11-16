---
article_id: cf792b6d62d3071a5718
source_content_hash: 536d23e02d7637e028ba28f69c02eba5cd92a018a57169f361406b6b4c11ff06
source_summary_hash: 645bd624de9fc4bdd33ace19c7727e9a2f5562db85fa87da8c2a77719c3e4901
generated_at: '2026-11-16T12:55:11+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the old Calendar url will simply redirect to the new one
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:55:11+00:00'
  input_hash: 0713ccc46dcb0cfdcb3a8a97e46b52d38bf367dca1f79d0ca03c4dbc9df3acdd
---

# Google Calendar Main URL Moves to calendar.google.com

The blog announced that Google Calendar would change its main URL from www.google.com/calendar to calendar.google.com, while the old URL would redirect automatically. Chrome extensions and custom tools that depend on the old URL would need updates, and users of gentle notifications would need to grant notification permission again. The change was planned for staged Rapid and Scheduled releases.

## Practical use

Administrators could check internal and third-party browser extensions, tools that parse the old URL, and notification permission flows to reduce access or reminder problems during the migration.

## Evidence and limitations

This was a 2015 official rollout plan, and exact dates depended on the launch calendar at that time; redirection did not guarantee that every extension would work without an update.

[Source](https://workspaceupdates.googleblog.com/2015/09/upcoming-change-to-google-calendar-url.html)
