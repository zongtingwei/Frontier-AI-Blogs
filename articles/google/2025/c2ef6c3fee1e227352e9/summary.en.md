---
article_id: c2ef6c3fee1e227352e9
source_content_hash: dae90a4b15fc5c9160c9a27848eee46b238eb736c00c159be28da40bd991be1d
source_summary_hash: be0340b9eb25fbaeec6dec1a650b5a62f7d914d6f1fd02d69dabbdb1166ccdbb
generated_at: '2026-11-16T11:36:55+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Users cannot override the Gemini conversation history settings configured
  by their admin.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:36:55+00:00'
  input_hash: 4761bc5604f03f1c0d5f5f0db29533e253bd866444c594cc485c0bfc3717626f
---

# Gemini App Conversation History Controls: Preconfiguration, Retention, and Rollout Completion

The blog describes administrator preconfiguration of Gemini app conversation history, enabled by default with 18-month retention and automatic deletion of older activity; users could not override administrator settings, which also superseded earlier personal settings. When history was disabled, new chats remained in accounts for up to 72 hours to provide the service and process feedback, without appearing in activity history, while existing history remained subject to the retention period. The settings interface began rolling out on May 5, 2025; a May 8 update anticipated enforcement beginning May 22, and a June 5 update confirmed rollout completion.

## Practical use

Helps organizations define Gemini chat retention settings and distinguish disabling history from immediately deleting existing conversations.

## Evidence and limitations

The update applied to Workspace users with access to the Gemini app, without changing the app's service setting or affecting Gemini within Workspace apps such as Gmail. The source states that chat content remained subject to the described enterprise privacy and security protections regardless of the history setting.

[Source](https://workspaceupdates.googleblog.com/2025/05/pre-configure-the-gemini-app-conversation-history-admin-setting.html)
