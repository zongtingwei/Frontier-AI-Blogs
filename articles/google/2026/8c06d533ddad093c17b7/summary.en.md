---
article_id: 8c06d533ddad093c17b7
source_content_hash: 0be20b007c4f52f463fbde920d61cd086181093671fe31e27b2f2ec600796879
source_summary_hash: ab15b34119f90e8c1395672a3d56e0bacccab1009c6b5f0e2b947da804c1430c
generated_at: '2026-11-16T11:31:45+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: that allow end users to manage their own chat activity.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:45+00:00'
  input_hash: 94f2a0c118911fa481d3f21841f2c6e57e72f5665806480f5e138ad33d1fe6ce
---

# Gemini adds administrator controls for temporary chats and conversation deletion

The blog introduced two administrator controls for the Gemini app: whether users could have temporary conversations that were not saved to chat history, and whether they could delete individual chats or their entire history. Both settings were enabled by default, could be disabled at the domain, organizational unit, or group level, and applied to all Google Workspace customers. Administrator controls began rolling out on June 15, 2026, with user-facing features scheduled to start on June 21; both had an expected visibility window of five to seven days.

## Practical use

The controls helped organizations configure users' permissions to manage personal chat records and incorporate temporary conversations and history deletion into account administration.

## Evidence and limitations

User access depended on administrator settings. Any configured Google Vault retention rules would still be honored. Deleting a chat or excluding it from visible history therefore could not be interpreted as bypassing retention rules or completely erasing all retained data.

[Source](https://workspaceupdates.googleblog.com/2026/06/temporary-chats-and-conversation-deletion-control-for-gemini.html)
