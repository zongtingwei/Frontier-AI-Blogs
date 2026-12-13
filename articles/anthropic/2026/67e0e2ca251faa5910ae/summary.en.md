---
article_id: 67e0e2ca251faa5910ae
source_content_hash: 263a31bf106969eebf997ebe1e683514e9d788608d170ac9435f0ac40c8c4eda
source_summary_hash: 5aa428ba0bef5b2a80b8e796736118f43338bc0c5172b4d47fe8caa0bb08c052
generated_at: '2026-12-13T12:40:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Most reviews now finish about 3x faster (~20 minutes down to 6-10 minutes)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:54+00:00'
  input_hash: 8929c3b426ca2934e48571353f53972d54607d919619a642d65c20bb5a9f44cc
---

# Code Review is now generally available

Anthropic's Code Review has ended its research preview and is now generally available to Claude Team and Enterprise organizations, automatically running reviews on new pull requests. The company reports most reviews are now about 3x faster (roughly 20 minutes down to 6-10 minutes), with findings explaining the issue, trigger conditions, and how to fix it; admins can choose Quick, Standard, or Deep review intensity per repository. Eligible enterprises can claim at least $10,000 in Code Review credits before January 15, 2027, and claimed credits expire after 30 days.

## Practical use

Helps Team/Enterprise admins understand how to enable the feature (turning it on in Claude Code settings, installing the GitHub App, selecting repositories) and pick review intensity by repository importance; developers get automatic review of new PRs with no configuration needed.

## Evidence and limitations

The speed improvements and bug-catching effectiveness are Anthropic's own reported figures and preview-period user feedback, with no independent evaluation data; the feature is limited to Team and Enterprise plans, and credits come with terms and conditions.

[Source](https://claude.com/resources/articles/code-review-is-now-generally-available)
