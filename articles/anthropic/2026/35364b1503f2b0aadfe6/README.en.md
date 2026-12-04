# claude plugin eval Tests Whether Plugin Changes Help or Hurt

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-11

The post announced that `claude plugin eval` could run a plugin's eval suite against Claude Code and return scored, reproducible results as JSON and an HTML report. This allowed developers to determine whether a change made a plugin better or worse before shipping it. Available options were accessible through `claude plugin eval --help`.

## Practical use

It supports repeatable pre-release comparisons of plugin changes through structured scores and an HTML report.

## Evidence and limitations

The assessment depends on the plugin's own eval suite; the post did not define its scoring criteria or establish comprehensive quality across real-world use cases.

[Source](https://claude.com/changelog/claude-plugin-eval)
