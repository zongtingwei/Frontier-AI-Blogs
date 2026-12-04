---
article_id: fba6b58be2c4a40a88fb
source_content_hash: dd747b39c3dc0c50fcf4bf2a80c50082bd0180ac754cc8f7963ad4c94c657670
source_summary_hash: b81fc52a8c3934c48327a09ef8354b536a82b0b4514b8266c567d47200766344
generated_at: '2026-12-04T12:16:10+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Owners on Enterprise plans can now give each group its own
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:10+00:00'
  input_hash: f9e40a4779eeb76e3cc0756a9b9e5d48825cea60a62f63b04978d1720e1effe5
---

# Group-Based Settings for Claude Code

The changelog announced that Owners on Enterprise plans could assign each group its own server-managed Claude Code settings instead of using one organization-wide configuration. Groups could come from an identity provider through SCIM or be created in the admin console. Administrators ranked groups, and each member received the entire configuration of their highest-ranked group without merging configurations. Members in no group received the Everyone else configuration if one was set, or no server-managed settings otherwise. An Owner or Primary Owner could switch to group-based configurations and switch back; before switching, the Check effective settings tool showed what a member would receive. Configuration began in Claude Code managed settings, with documentation explaining group settings.

## Practical use

This supports team-specific model and tool policies and lets administrators inspect each member's complete effective configuration before changing modes.

## Evidence and limitations

Group-based settings were generally available except for organizations with HIPAA enabled, and a group's model limits applied only in local sessions. Nothing changed until an authorized owner switched modes; the post did not assess administrative outcomes.

[Source](https://claude.com/changelog/claude-code-settings-by-group)
