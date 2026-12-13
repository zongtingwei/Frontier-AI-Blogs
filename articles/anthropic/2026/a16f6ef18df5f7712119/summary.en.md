---
article_id: a16f6ef18df5f7712119
source_content_hash: 62aed4ada28f5800ee1be981700580c146ff57cf020dfe3e0ac36f1a9888132f
source_summary_hash: a13c950ca09e330eaf472f996508956d330d4a8bc053fc08ad7520493f812a5f
generated_at: '2026-12-13T12:40:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: I've found that working with Fable is an iterative process of discovering
  my unknowns before, during, and after implementation.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:44+00:00'
  input_hash: dec5841113891a5f1bdbe37e07b7fed8f61c135ebd0937dff3bb1b957e0deb33
---

# A field guide to Claude Fable 5: Finding your unknowns

The author describes a workflow for using the Claude Fable model in Claude Code, arguing that output quality depends on the user's ability to clarify unknowns. They categorize unknowns into four types (known knowns, known unknowns, unknown knowns, unknown unknowns) and give patterns with example prompts for three phases: before implementation (blind-spot scans, brainstorming and prototypes, interviews, reference code, implementation plans), during implementation (implementation notes recording deviations from decisions), and after implementation (pitch documents, quizzes). An example walks through using Claude Code to edit the Fable launch video end to end.

## Practical use

Provides a set of prompt patterns and examples that can be directly applied to agentic coding, for surfacing blind spots before writing code, clarifying preferences through prototypes, substituting reference code for hard-to-articulate requirements, and tracking model changes via implementation notes and quizzes.

## Evidence and limitations

The content is the author's personal workflow and experience, published on Anthropic's official blog; results vary by project, codebase, and user experience. It contains no controlled experiments or quantitative benchmarks.

[Source](https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns)
