---
article_id: abb942f337e217d5ca58
source_content_hash: b52040bebf64d71341c299ff90aa2af943e8f97a0d0a54f3312ff8adf3eadda4
source_summary_hash: 7a54e3430320c04c7031817837f3a64b03e1f55132ce0a80d9c36ccd9b8ff846
generated_at: '2026-12-19T06:35:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a cloud-based software engineering agent that can work on many tasks
  in parallel
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:13+00:00'
  input_hash: 629b411822212b3152d998a68625cb0e8c1c82909a8ddd15bab529049a3d27f2
---

# Introducing Codex

OpenAI announced Codex as a research preview: a cloud-based software engineering agent that can handle many tasks in parallel, powered by codex-1, an o3 variant optimized for software engineering and trained with reinforcement learning on real coding tasks. It can write features, fix bugs, answer codebase questions, and submit pull requests for review; each task runs in an isolated sandbox preloaded with the repository, tasks are assigned via Code/Ask in the ChatGPT sidebar, typically take 1–30 minutes, and results include terminal logs and test output citations that can be further edited, turned into GitHub PRs, or integrated locally. An AGENTS.md file guides repo navigation, test commands, and project conventions; at launch it was available to Pro, Enterprise, and Business users with internet access disabled during execution (limited to preinstalled dependencies via GitHub repos and setup scripts), and codex-mini-latest, an optimized o4-mini, became the default Codex CLI model priced at $1.50 per million input tokens and $6 per million output tokens, with a 75% prompt-caching discount.

## Practical use

Documents how Codex worked at the time, environment configuration (AGENTS.md, setup scripts), availability and pricing, plus official advice: assign multiple agents well-scoped tasks and have humans review and verify all generated code before integrating and executing it.

## Evidence and limitations

This is a May 2025 launch post officially flagged as outdated (a June 3 update added Plus-user access and an optional internet mode; check the changelog and docs). It was a research preview lacking frontend image input and mid-task steering; 23 SWE-Bench Verified samples were excluded due to internal infrastructure, and early use cases (Cisco, Temporal, Superhuman, Kodiak) are partner self-reported results.

[Source](https://openai.com/index/introducing-codex)
