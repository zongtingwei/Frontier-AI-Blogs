---
article_id: 480dd369b21eec5546d2
source_content_hash: 69f847bdc8523a9d849c7067c3d57540b1d37cd627855f1e0138c020020a1931
source_summary_hash: 298e5b1c7e924eedf3fe60d7676f3177e3032f72eb7eec45618db7ddfbc4150d
generated_at: '2026-12-13T12:40:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: inference hooks send prompts and tool calls to your data security tools
  for a check
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:51+00:00'
  input_hash: b93f4f6f168c7857b5921c6cd5fd7ebc4c43953d8e3565eb3196f16738c6ff64
---

# More visibility and control over Claude Enterprise for security teams

The blog describes new Claude Enterprise visibility and control features for security teams: a Security Center that compares chat, Cowork, and Claude Code settings against Anthropic-recommended configurations and exports reports; generally available inference hooks (prompt hooks and pre-tool-call hooks) that send prompts and tool calls to enterprise data security tools for inspection; and centralized management via a unified admin.claude.com console supporting multiple identity providers and parent-organization roles. Additional features include an Admin API for forcing member logouts, self-serve IP allowlisting, blocking personal Claude accounts on managed devices, and running EDR sensors in detection mode (non-blocking) within Cowork's local VMs.

## Practical use

Enterprise security and IT admins can learn each feature's purpose, configuration entry point, and availability (beta or generally available) to evaluate deployment security audits, DLP policy integration, and device control.

## Evidence and limitations

Most features are in beta (Security Center, member logout, IP allowlisting, Claude Desktop admin settings, EDR integration); the Security Center only offers guidance based on Anthropic recommendations, not compliance certification or guarantees. EDR coverage applies only to users' local VMs, not cloud Cowork sessions, and sensors detect without blocking; centralized management settings cannot be undone once set.

[Source](https://claude.com/resources/articles/claude-enterprise-security-updates)
