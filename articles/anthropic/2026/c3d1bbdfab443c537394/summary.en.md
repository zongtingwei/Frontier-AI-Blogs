---
article_id: c3d1bbdfab443c537394
source_content_hash: 9787f60b50ebb185d78ae98457c28a100b001e70f8865d9c91e5bc68dc1797cf
source_summary_hash: 0c5a62eb3a6cde8be8960e2b23aaf69ecac70806ba03c0a50128f6432a6fee11
generated_at: '2026-11-19T03:46:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: every part of the service runs in your own cloud or on-premise, including
  the harness
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:47:02+00:00'
  input_hash: 13114cfbd4a5b3181fcf792122137d679756a9e3411e04ca6782320efd96fad8
---

# Operate Claude Managed Agents inside your security perimeter

Anthropic announced self-hosted Claude Managed Agents (private beta) letting enterprises run the agent harness, sandboxes, credential vaults, and session history entirely in their own cloud or on-premise environments, with a choice of where model requests go: Anthropic, Amazon Bedrock, Google Agent Platform, Microsoft Foundry, or their own gateway. The architecture follows four principles: separating the brain (harness) from the hands (sandbox), keeping credentials out of the sandbox, restricting network access via allowlists, and exporting full session records via OpenTelemetry.

## Practical use

Helps security and platform teams that need to run unattended agents (e.g., fixing builds, testing releases, triaging alerts) in their own environment evaluate deployment options; developers can learn about the same core API as the managed version plus compliance options like zero data retention (ZDR) and bring-your-own keys.

## Evidence and limitations

The feature was in private beta, requiring contact with the Anthropic customer team for access. The post is an official product announcement with no real deployment cases or performance data.

[Source](https://claude.com/resources/articles/self-hosted-claude-managed-agents)
