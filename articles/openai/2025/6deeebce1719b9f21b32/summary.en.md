---
article_id: 6deeebce1719b9f21b32
source_content_hash: 2b435c34e041e700683f1f407bc3cff6d694dd0171921707dc78db210fd90e80
source_summary_hash: d7dce0e4ef56bae15b8b3ec0bfa749667cce7a2a7a2949688e2b7b4240a16b51
generated_at: '2026-12-19T06:35:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑5‑Codex uses 93.7% fewer tokens than GPT‑5. Conversely, for the
  top 10%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:07+00:00'
  input_hash: 6a37f43384b012114acbc051a5e6a9d938bc2098b0b99e989d72b8347926ea81
---

# Introducing upgrades to Codex

OpenAI released GPT-5-Codex, a version of GPT-5 optimized for agentic coding in Codex, trained on building projects from scratch, adding features and tests, debugging, large-scale refactoring, and code review. The model dynamically adjusts its thinking time to task complexity—in tests it once worked independently for over 7 hours; on OpenAI employee traffic, the simplest 10% of requests used 93.7% fewer tokens than GPT-5, while the most complex 10% spent twice as long reasoning and iterating. The release also updates Codex CLI (image input, to-do lists, three approval modes), IDE extensions (VS Code, Cursor, etc.), cloud environments (container caching cut median task completion time by 90%), and automated code review on GitHub.

## Practical use

Developers can learn GPT-5-Codex's capability boundaries and recommended usage (only for Codex-style agentic coding tasks), how to use the new features across CLI, IDE, cloud, and GitHub, usage limits by ChatGPT plan, and security settings such as sandbox network access disabled by default with configurable trusted domains.

## Evidence and limitations

Most evaluation data is OpenAI self-reported (employee traffic token comparisons, internal human evaluations of code review), and efficiency figures come from official reports; the blog recommends Codex as a supplement to, not a replacement for, human review. GPT-5-Codex is officially rated High capability for biology and chemistry with safeguards in place, and the post reflects conditions at release time since model snapshots are updated regularly.

[Source](https://openai.com/index/introducing-upgrades-to-codex)
