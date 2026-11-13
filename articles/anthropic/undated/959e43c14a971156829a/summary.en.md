---
article_id: 959e43c14a971156829a
source_content_hash: f6f24dd97120465298a5ce76de7bfd30368b9d395520e8b8c9969e4f2bb02320
source_summary_hash: 3f08b796b07f13b4f889b2c04146d1d234fd63a3bff614c586975a33b512f4aa
generated_at: '2026-11-13T10:51:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Each transformation required engineers to write deterministic scripts
  using abstract syntax tree (AST) manipulation or regex patterns.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: 0a82e4c1d565be0f37d7c144f4eafadd56289e6330db1bc469af22497c2362ac
---

# Spotify cuts migration time by 90% with Claude Agent SDK

Spotify integrated the Claude Agent SDK into Fleet Management to drive cross-repository code migrations from natural language, covering Java type conversions, framework upgrades, and dependency-aware configuration changes. Agents run formatting, static checks, builds, and tests before submitting pull requests, and engineers can launch tasks via versioned prompts or Slack. The company reports over 650 agent-generated pull requests merged into production per month and migration engineering time reduced by up to 90%.

## Practical use

Useful for platform teams with large codebases, especially how component standardization, clear ownership, versioned prompts, and automated verification can slot semantic migrations into existing engineering workflows.

## Evidence and limitations

Efficiency and merge counts are company self-reports without a unified task sample, full statistical methodology, or defect rates; the up-to-90% figure does not apply to all migrations. Deeper CI integration and macOS/iOS expansion remain future plans.

[Source](https://claude.com/customers/spotify)
