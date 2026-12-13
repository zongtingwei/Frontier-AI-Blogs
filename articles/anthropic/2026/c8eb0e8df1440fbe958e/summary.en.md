---
article_id: c8eb0e8df1440fbe958e
source_content_hash: e4e1cc78018e6444e1ef5091e42118924dc44d08166f97889f9199f58184ef97
source_summary_hash: 4b4bc068ec7d374b54b0e6bd49e162eff07f1e32ae39b6cc66cde9ad2893ca0e
generated_at: '2026-12-13T12:40:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The testers caught the dangerous command just 13.6% of the time (143
  of 1,053), while auto mode blocked 89%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:47+00:00'
  input_hash: b20db33b02a72fc470117e719663d833cb4e78311fa724b8f1c0bce6bf092ecf
---

# Auto mode is now the default in Claude Code for Pro, Max, Ultra, and Team plans

Starting August 14, 2026, Claude Code enables auto mode by default for new Pro, Max, and Team sessions, extending to most Claude apps on October 22. Auto mode uses a classifier to review every tool call instead of per-action permission prompts, falling back to manual approval after three consecutive or twenty cumulative blocks. In a blind test with 1,053 paid testers, humans caught only 13.6% of dangerous commands versus 89% for auto mode; internal and third-party red-teaming cut classifier misses from 12% to 7%, and all 720 attacks across 72 indirect prompt-injection scenarios from Trajectory Labs failed. Teams & Enterprise adopters report roughly 25% more PRs from auto mode users, and Adobe, Nuro, Gusto, and Garner Health use it as a production default.

## Practical use

Explains how auto mode works (classifier, hard-deny rules, git status checks, prompt-injection screening) and its configuration via defaultMode and disableAutoMode admin settings. Organizations deciding whether to enable it by default can reference the security comparison data and real interception cases.

## Evidence and limitations

Security data comes from internal red teams, commissioned third-party evaluations (Apollo Research, Trajectory Labs), and paid testers in controlled settings, not real traffic. The 7% miss rate applies to synthetically constructed attack sets and should not be read as a real-world miss rate; prompt-injection testing targeted Claude Code v2.1.205 and Codex v0.144.5 (July 2026) and excluded built-in protections from first-party browser integration. The enterprise PR increase is self-reported, and Anthropic notes the classifier cannot eliminate all risk.

[Source](https://claude.com/resources/articles/auto-mode-default-in-claude-code)
