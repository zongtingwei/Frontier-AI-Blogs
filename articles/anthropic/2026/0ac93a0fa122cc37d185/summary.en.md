---
article_id: 0ac93a0fa122cc37d185
source_content_hash: ba4b51c5fe87259ddbb7b7811e623a4a846ff0a7682cc85a188da64e518df0b6
source_summary_hash: 0324d35ee2b05f329f6e4e2ab87dd12bfabdd9d238f4853ba8104caaa8578230
generated_at: '2026-12-04T12:17:14+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Memory for Claude Managed Agents is now available in public beta
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:14+00:00'
  input_hash: 109e502b4f20b7658a67a5137467a27adfcfe767d05611206c7f249b50999449
---

# Memory for Claude Managed Agents Enters Public Beta

The blog announced that Memory for Claude Managed Agents was available in public beta, allowing agents to carry what they learned from one session into the next instead of starting from zero each time. Memory mounts onto a filesystem, and Claude reads and writes it using the same bash and code execution tools already used for agentic work. Because memories are stored as files, they can be exported, managed through the API, and controlled according to what an agent should keep.

## Practical use

This helps developers using Managed Agents at the time understand how cross-session memory works and how files and the API can be used to export, manage, and control retained agent content.

## Evidence and limitations

The original text is only a brief public-beta feature announcement and provides no memory-performance evaluation, storage limits, privacy or security details, or general-availability date.

[Source](https://claude.com/changelog/managed-agents-memory-beta)
