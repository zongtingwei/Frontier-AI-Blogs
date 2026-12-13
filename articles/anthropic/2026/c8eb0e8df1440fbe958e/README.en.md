# Auto mode is now the default in Claude Code for Pro, Max, Ultra, and Team plans

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-07

Starting August 14, 2026, Claude Code enables auto mode by default for new Pro, Max, and Team sessions, extending to most Claude apps on October 22. Auto mode uses a classifier to review every tool call instead of per-action permission prompts, falling back to manual approval after three consecutive or twenty cumulative blocks. In a blind test with 1,053 paid testers, humans caught only 13.6% of dangerous commands versus 89% for auto mode; internal and third-party red-teaming cut classifier misses from 12% to 7%, and all 720 attacks across 72 indirect prompt-injection scenarios from Trajectory Labs failed. Teams & Enterprise adopters report roughly 25% more PRs from auto mode users, and Adobe, Nuro, Gusto, and Garner Health use it as a production default.

## Practical use

Explains how auto mode works (classifier, hard-deny rules, git status checks, prompt-injection screening) and its configuration via defaultMode and disableAutoMode admin settings. Organizations deciding whether to enable it by default can reference the security comparison data and real interception cases.

## Evidence and limitations

Security data comes from internal red teams, commissioned third-party evaluations (Apollo Research, Trajectory Labs), and paid testers in controlled settings, not real traffic. The 7% miss rate applies to synthetically constructed attack sets and should not be read as a real-world miss rate; prompt-injection testing targeted Claude Code v2.1.205 and Codex v0.144.5 (July 2026) and excluded built-in protections from first-party browser integration. The enterprise PR increase is self-reported, and Anthropic notes the classifier cannot eliminate all risk.

[Source](https://claude.com/resources/articles/auto-mode-default-in-claude-code)
