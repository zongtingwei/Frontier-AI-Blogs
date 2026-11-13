---
article_id: 4ec03078d3169fe59abb
source_content_hash: f9c2ec783d32e7b6c331102b565ee1987828860b195a96ab2b8ed1dfb74c823b
source_summary_hash: ba3a25a5294cf5f36684ff5931c31b5c24d5782cab081ba10e1f773f4a83ff78
generated_at: '2026-11-13T10:49:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Both models can use tools in parallel, follow instructions more precisely
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:12+00:00'
  input_hash: 1b19f6b58461129c1a63b5caa55d55b9c051f60943fa067877e65d1c3e3ba237
---

# Introducing Claude 4

The article launches Claude Opus 4 and Sonnet 4, introducing instant answers, extended thinking, tool use during thinking, parallel tool execution, and memory capability when granted local file access. The company reports 72.5% and 72.7% on SWE-bench respectively, with customer cases showing long-task and code-editing performance. Claude Code became generally available with expanded IDE and background workflows, and the API added code execution, MCP connector, file management, and one-hour caching.

## Practical use

Useful for comparing the two models' positioning and understanding how coding agents combine tool execution, file memory, and IDE integration; the benchmark methodology notes also help scrutinize leaderboard scores.

## Evidence and limitations

Benchmark scores and customer testimonials do not directly equal real project benefits; some results used extended thinking or extra parallel compute, the SWE-bench comparison involved different problem subsets, and memory depends on developers providing file access.

[Source](https://www.anthropic.com/news/claude-4)
