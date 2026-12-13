# Onboarding Claude Code like a new developer: Lessons from 17 years of development

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-28

Brendan MacLean of the University of Washington's MacCoss Lab applied his 17 years of experience onboarding new developers to Claude Code while managing Skyline, a 700,000-line C# protein analysis software codebase. He stores AI context in a separate pwiz-ai repository, uses CLAUDE.md for environment setup guidance, encodes domain knowledge in skills (such as a debugging skill enforcing root-cause analysis), and integrates real data like test results, exception reports, and support threads via MCP. The post reports that the shelved Files View panel was completed in two weeks, daily test summaries were automated, and team members mostly direct Claude Code to develop new features.

## Practical use

Offers reusable practices for developers maintaining large legacy codebases: a separately versioned context repository, a skills library built on 'reference, don't embed', MCP integrations for data access, and treating context as a shared team asset rather than individual memory in an open-source project.

## Evidence and limitations

This is a self-reported account by a developer ambassador on the official blog, a single case with no independent evaluation; specific timelines (such as completing Files View in two weeks) are self-reported, and results depend on prior context investment and project conditions, so they cannot be generalized.

[Source](https://claude.com/resources/articles/onboarding-claude-code-like-a-new-developer-lessons-from-17-years-of-development)
