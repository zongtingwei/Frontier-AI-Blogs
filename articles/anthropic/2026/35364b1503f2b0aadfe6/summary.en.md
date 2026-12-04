---
article_id: 35364b1503f2b0aadfe6
source_content_hash: 1fa26a26b5eeb6507bb8e42d27e58fd6a7953e755132bc0008409a5ea82a882e
source_summary_hash: f67394b0fd6b363130aad72266d9d3fe15e4fab40aa01506d8c3c84545599463
generated_at: '2026-12-04T12:16:43+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: claude plugin eval runs a plugin's eval suite against Claude Code and
  returns scored, reproducible results
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:43+00:00'
  input_hash: d02120487a4f63386cd613cbb150aa8104aa5b8ae916b383ff460f5c523151f8
---

# claude plugin eval Tests Whether Plugin Changes Help or Hurt

The post announced that `claude plugin eval` could run a plugin's eval suite against Claude Code and return scored, reproducible results as JSON and an HTML report. This allowed developers to determine whether a change made a plugin better or worse before shipping it. Available options were accessible through `claude plugin eval --help`.

## Practical use

It supports repeatable pre-release comparisons of plugin changes through structured scores and an HTML report.

## Evidence and limitations

The assessment depends on the plugin's own eval suite; the post did not define its scoring criteria or establish comprehensive quality across real-world use cases.

[Source](https://claude.com/changelog/claude-plugin-eval)
