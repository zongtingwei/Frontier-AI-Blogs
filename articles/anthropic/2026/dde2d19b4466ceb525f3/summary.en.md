---
article_id: dde2d19b4466ceb525f3
source_content_hash: 3806ef231e72fabba261256c345875f7b31ef9e526998ac5f1f797e34bedb20e
source_summary_hash: 79ce9add92ed078a4bfe1e544528d0421063209d93301fc07c5b5a2825e65f0b
generated_at: '2026-11-13T10:46:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The API does not log inference activities, such as user interactions
  with the model or model activities.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:06+00:00'
  input_hash: fde5ec991c0cca4070ba1b5d8514fac3e28add9b89c1dda21199160e94ad7c7b
---

# Audit Claude Platform activity with the Compliance API

The article describes the then-new Compliance API for Claude Platform, letting administrators retrieve organizational audit logs filtered by time, user or API key and feed them into existing compliance systems. Logs cover access-permission and configuration changes, logins/logouts, and resource operations on files and skills, but do not record user-model interactions or model activity. Enablement requires contacting the customer team, logs accumulate only from the enablement date, and platform and Enterprise activity can be aggregated under one parent organization.

## Practical use

Suitable for security and compliance teams planning log ingestion, event filtering and organization-level auditing, and for clarifying observability scope and enablement timing upfront.

## Evidence and limitations

No pre-enablement history is available, and inference activity is excluded; obtaining audit logs does not by itself satisfy all industry-specific compliance requirements.

[Source](https://claude.com/resources/articles/claude-platform-compliance-api)
