---
article_id: 95c2a6227805c802619b
source_content_hash: 1875ef557fd43c4a06d16d05b205ce969023d5ca26ca7e7158c5df769f42fb39
source_summary_hash: 24c925b7d2f00fa002975c802fa224817f95d6c83260e4e037002a61def8f098
generated_at: '2026-11-13T10:47:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Every publish is a new version at the same link, with version history
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: d93bfec90dd30e02908a67bb6f76d26fc4fa1166e00926b0c21e1ce55be14390
---

# Claude Code now supports artifacts

The article introduces Artifacts in Claude Code (at the time in beta), which use session, codebase, and connector context to turn investigations, code reviews, or data analyses into interactive web pages, with updates published at the same link and restorable version history. Pages are visible only to the author by default; even after sharing, access is restricted to authenticated members within the organization and cannot be public. The feature was available in beta to Team and Enterprise organizations, creatable from the CLI and desktop app.

## Practical use

Offers teams a way to turn agent work into shareable incident timelines, PR explanations, kanban boards, or checklists, reducing the need to repeatedly re-explain investigation background and progress to colleagues.

## Evidence and limitations

The use cases rest mainly on examples and internal testing experience, with no quantitative validation of collaboration efficiency. Generated pages depend on existing session context and are not independently audited; the feature scope and organizational access restrictions reflect the status at that time.

[Source](https://claude.com/resources/articles/artifacts-in-claude-code)
