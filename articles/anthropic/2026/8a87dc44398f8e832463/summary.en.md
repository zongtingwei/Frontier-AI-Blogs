---
article_id: 8a87dc44398f8e832463
source_content_hash: 818c35bedcfc44997239c36de5bab097da2e864021eea813ab4c0408ab85a60e
source_summary_hash: 5e27960066250fa39a99f2146ba8a0558447381ef798cb81dfe5dd5605cd0f08
generated_at: '2026-12-22T05:58:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our best practices moved from the prompt to your setup.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:44+00:00'
  input_hash: 42dc752851bf07f303fa921d689cde1299d490535a07518b99208e70ec2f9b4d
---

# Rethinking Claude Code best practices

The blog argues that Claude Code best practices have shifted from prompting to environment setup, covering onboarding, approvals, checks, and orchestration for long-running sessions. It explains cleaning outdated CLAUDE.md instructions with /doctor prompt-audit, configuring autoMode settings and deny rules, isolating risk via sandboxing or cloud sessions, having Claude self-verify with acceptance tests, Stop hooks, and scripts/check.sh, gating merges with CI, CODEOWNERS, and Claude Code Review, and using Projects main sessions to orchestrate multiple threads.

## Practical use

Readers can follow step-by-step instructions to audit and clean CLAUDE.md, tighten permissions and sandboxing, set up Stop hooks and CI checks, enabling safer unattended long-running Claude Code sessions that produce code passing checks. The post ends with a complete configuration prompt that can be pasted directly into a session.

## Evidence and limitations

All reported figures are company-reported: in an experiment with 1,053 paid testers, only about 14% detected dangerous commands, and auto mode blocked 89%; that test only measured detecting a single planted command, not real-world blocking rates in everyday sessions. The sandbox is not a security boundary and malicious code may still bypass it, Bash rules match only command text, cloud threads do not load repo deny rules and hooks, and some features (Projects, PR Steward, Claude Approvals, scheduled tasks) are beta or research preview, so settings should be checked against current documentation.

[Source](https://claude.dev/blog/rethinking-claude-code-best-practices)
