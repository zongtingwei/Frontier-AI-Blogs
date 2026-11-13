---
article_id: f97d8f4e601b342b1568
source_content_hash: 16943ef97f1699d7b33600c3dfcddebc8ed576513d49a082d826d6c45490596c
source_summary_hash: 0c5116c31762da06bc2097c827d02ea0138e1dadd6d02fd9df9bea6283beab93
generated_at: '2026-11-13T10:48:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Agent view improves visualizing and interacting with your Claude Code
  sessions in the CLI.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: a642a47541ad3795e625dd538dff25ed1a3d11512801ae47d27f1a20e92d29af
---

# Agent view in Claude Code

The article introduces agent view in Claude Code, a unified list for managing multiple sessions showing states such as waiting for input, running, or completed, along with recent replies and interaction times. Users can preview the last turn, reply directly to pending items, or open the full session, and can move existing sessions to the background or launch background tasks directly. At the time, the feature was a research preview available to listed subscription and API plans, subject to standard rate limits.

## Practical use

Suited to developers juggling parallel coding tasks, long-running jobs, and codebase Q&A, reducing terminal switching and overlooked pending items.

## Evidence and limitations

Early usage patterns are observational cases; the article does not quantify efficiency gains or explain how code conflicts or shared state are handled across parallel sessions.

[Source](https://claude.com/resources/articles/agent-view-in-claude-code)
