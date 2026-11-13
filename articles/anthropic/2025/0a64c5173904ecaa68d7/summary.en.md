---
article_id: 0a64c5173904ecaa68d7
source_content_hash: 4dbe98556d5cdb6fca65a6d52f54053f6648ff2a5ea800345fe9deee66c4360c
source_summary_hash: 4d76f72465eb23e1b6847cd83f9490a8fd8587cd1af40d5f8bd86fced14c5a65
generated_at: '2026-11-13T10:46:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Each session runs in its own isolated environment with real-time progress
  tracking
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:04+00:00'
  input_hash: 7ce06c26137a50fc5b4528b2cb22f13a61e355c58ad27d3b756d2f33f0308158
---

# Claude Code on the web

The article introduces Claude Code on the web, launched as a research preview: after connecting a GitHub repository, coding tasks can be delegated to isolated cloud sessions that run in parallel across multiple repos, with progress tracking, task adjustments, and automatic PR creation. Execution environments have network and filesystem restrictions with configurable allowed domains, and cloud sessions share usage limits with other Claude Code use; a September 2026 header update notes it was renamed Cloud sessions and made generally available to listed individual and organization subscribers.

## Practical use

It helps readers understand the typical workflow of browser-based coding delegation and how cloud parallel tasks, repo authorization, test dependency access, and shared limits relate.

## Evidence and limitations

The research preview at publication and the later header update represent different points in time. The article provides no quantitative validation of code correctness, safeguard effectiveness, or development efficiency.

[Source](https://claude.com/resources/articles/claude-code-on-the-web)
