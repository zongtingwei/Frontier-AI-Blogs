---
article_id: 0ed96e1536caec1ae1c1
source_content_hash: a1bf7aabadfa8fd1679f01da78a1379a625e3657045403eb5b06086a0161e853
source_summary_hash: e391f39f2302ebf0d1669984904a5816878c893312963c2fd1a98aea1a6ed035
generated_at: '2026-11-13T10:46:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Each task gets a fresh virtual machine with your repository cloned
  onto a new branch
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:12+00:00'
  input_hash: ed388c2f855f6d52c52fa48dca4ef708ca723aa4cd7d0a71e536a5ca580670a3
---

# Claude Code in the cloud: a field guide to cloud sessions

The article explains how Claude Code cloud sessions ran at the time: each task gets its own virtual machine and branch, execution continues after the local machine goes offline, and repos are accessed via restricted credentials. Using a small example repository, the author demonstrates parallel test fixes, documentation updates, and logging refactoring, showing how isolation reduces file and port conflicts and also its limitation that sessions cannot share fixes on other branches. The guide covers GitHub authorization, environment setup, bridging cloud and local work, and workflows requiring execution-verification commands.

## Practical use

Provides concrete guidance for splitting independent dev tasks, configuring cloud environments with runnable tests, and troubleshooting GitHub permissions, plus advice on splitting tasks by file boundaries and sequencing merges.

## Evidence and limitations

Timings and test results come from four real sessions on a small example repo with a fictional context and may not reflect large-project performance; with network set to None the Anthropic API is still reachable, and cloud isolation does not mean data never leaves the environment.

[Source](https://claude.dev/blog/claude-code-in-the-cloud)
