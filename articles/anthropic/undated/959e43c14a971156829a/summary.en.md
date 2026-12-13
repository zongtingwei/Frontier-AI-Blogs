---
article_id: 959e43c14a971156829a
source_content_hash: b768f54b5fd77e8a442dd1bc8e7e53eb7629c1481d06c5478842128e215d6a72
source_summary_hash: 551d25196b0ec2f776f20d4bff3f271ba5f20a1f0762d9ec622fc0584d6d2543
generated_at: '2026-12-13T12:42:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: generating more than 650 monthly pull requests merged into production,
  saving engineers up to 90% of the time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:42+00:00'
  input_hash: bfa98515019bfeac09c8dbfdf35401d9247d5101b039f2b415c253d4fa63688a
---

# Spotify cuts migration time by 90% with Claude Agent SDK

In July 2025, Spotify integrated the Claude Agent SDK into its Fleet Management framework as a background coding agent that generates merged pull requests from natural-language instructions, with formatting, lint, build, and test validation before submission. The company reports over 650 agent-generated PRs merged into production monthly, up to 90% engineering time saved on complex code migrations, and hundreds of engineers triggering automated code changes via Slack.

## Practical use

Shows a concrete architecture for large-scale semantic code migration using a background coding agent instead of AST/regex scripts (versioned prompts, Git orchestration, Slack triggers, hooks customization), plus company-reported efficiency figures and a validation workflow design worth referencing.

## Evidence and limitations

The figures are self-reported case results from Spotify and Anthropic, not independent benchmarks; the setup applies to Spotify's Backstage- and Fleet Management-based infrastructure, and migration outcomes vary by codebase and task type.

[Source](https://claude.com/customers/spotify)
