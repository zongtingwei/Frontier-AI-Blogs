---
article_id: 88026d3ebe922f0116c9
source_content_hash: 0795fd5ba9cf637e7b2d4aa56395d8e0dfab923c1184729e976f7a021c47a2fd
source_summary_hash: 7d6a5897ea60aee886c43286f5ee8f10c1782fc5c646ae40a06d754fbdaf6ecc
generated_at: '2026-12-01T04:38:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Start one conversation, and Claude runs the work in parallel threads.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-01T04:39:34+00:00'
  input_hash: 11b1f051dda49a8afe79d12179884742bdef2608f4dca2aeed90f367aed50c93
---

# Claude projects now in beta on Team and Enterprise plans

Anthropic announced a redesigned Claude projects experience in beta for Team and Enterprise plans. Each new project gets a coordinator conversation where users describe work and Claude splits tasks into independent parallel threads that inherit project instructions and memory, available on web, desktop, and mobile. Old projects are preserved as classic projects; upgrading is optional and only the creator can do it, and some organizations with shared projects or custom data retention configurations cannot upgrade yet.

## Practical use

Helps Team/Enterprise admins and members understand how to use the new projects, upgrade rules, admin toggles (Team on by default from December 9, Enterprise requires Owner enablement), usage billing split by entry point into Cowork or Claude Code, plus documentation and launch steps.

## Evidence and limitations

This is an official product announcement for a beta feature; unavailable for some organizations such as HIPAA configurations, zero data retention, customer-managed keys, or third-party access via Amazon Bedrock. Projects consume plan quota faster than single chats, and Enterprise project tags are in beta with some restrictions.

[Source](https://claude.com/resources/articles/claude-projects-beta-on-team-and-enterprise)
