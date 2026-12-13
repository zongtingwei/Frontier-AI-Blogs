---
article_id: 95c2a6227805c802619b
source_content_hash: c3954742179727bce6b51e09db68194f24ed9811857e48c033dc137e74a7d9a2
source_summary_hash: a43b72f962f0b3e9e3d13e0688f8ddf5264e8ff75bd6acaa28a9ced0977bea67
generated_at: '2026-12-13T12:40:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Artifacts is available in beta to Claude Team and Enterprise orgs,
  from the Claude Code CLI and desktop app
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:45+00:00'
  input_hash: 4aa0974bc596f41021f77abf7ffeb075734106ee0945a7b89a67310dd9fd6931
---

# Claude Code now supports artifacts

Claude Code adds an artifacts feature that turns a working session's full context (codebase, connectors, conversation) into live web pages—such as PR walkthroughs, incident timelines, dashboards, and release checklists—and updates the same link as the session progresses. Each artifact is visible only within the organization by default, with version history, gallery management, and compliance APIs. The feature is in beta for Claude Team and Enterprise orgs, available from the CLI and desktop app.

## Practical use

Shows how to generate shareable visual pages directly from Claude Code sessions to reduce team status-sync overhead; the article provides role-specific prompt examples (legal, security, SRE, engineering managers) usable as starting templates.

## Evidence and limitations

The feature is in beta, restricted to Claude Team and Enterprise orgs; pages can only be viewed by authenticated organization members, not publicly. The debugging examples come from official internal testing, not third-party validation.

[Source](https://claude.com/resources/articles/artifacts-in-claude-code)
