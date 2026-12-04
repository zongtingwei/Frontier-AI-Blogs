---
article_id: 33fb3186823967463d07
source_content_hash: 79ce6211921f2245cbc6f573b6cc3c710769998037560871e121bd435c1fc05c
source_summary_hash: b941856f450d2ded10d79b2e46f5caa57b0db2c51733bcf7debb7a7f0ae89340
generated_at: '2026-12-04T12:16:04+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: audit what applies in every Slack channel, including where each setting
  comes from
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:04+00:00'
  input_hash: 5564b2b0a69442e0b314539b97d50b6bf1eec04b6fb07dc2e3c55c612323d81c
---

# Claude Tag API Manages Slack Settings from Code

The blog announced that the Claude Tag API allowed users to manage Claude Tag from their own systems, including enabling Claude channel by channel through an approval workflow, keeping configuration in version control, and auditing what applied in every Slack channel and where each setting came from. The `/v1/organizations/claude_tag/` endpoints were in beta for Claude Enterprise and required the `experimental-claude-tag-2026-10-21` header. A Primary Owner created an Admin API key in claude.ai with the `read:claude_tag` or `write:claude_tag` scope; the API was not available to Claude Console organizations at the time.

## Practical use

Teams could integrate Slack channel configuration into approval, version-control, and audit workflows and trace the source of each setting.

## Evidence and limitations

The endpoints were in beta and limited to Claude Enterprise, with no availability for Claude Console organizations. Key creation and read or write operations depended on owner status and the assigned scope.

[Source](https://claude.com/changelog/claude-tag-api)
