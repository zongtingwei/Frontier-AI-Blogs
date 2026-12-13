---
article_id: 39f0f33146d8dde05c82
source_content_hash: f8317b17c36d67f6521e29452ade64273ed0dd3eb0860e7a73cc536652a76c11
source_summary_hash: afb86bafe6b246f0183a145525101574835e9ae693b440accbee33f566e3d4cf
generated_at: '2026-12-13T12:41:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The methodology that onboards new developers to MacCoss Lab's 700,000-line
  codebase works on Claude Code
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:05+00:00'
  input_hash: c8de49e8b3cf02187dea7a2a1e745f394a9fa91cdc83410bb418a5cd3a83f676
---

# Onboarding Claude Code like a new developer: Lessons from 17 years of development

Brendan MacLean of the University of Washington's MacCoss Lab applied his 17 years of experience onboarding new developers to Claude Code while managing Skyline, a 700,000-line C# protein analysis software codebase. He stores AI context in a separate pwiz-ai repository, uses CLAUDE.md for environment setup guidance, encodes domain knowledge in skills (such as a debugging skill enforcing root-cause analysis), and integrates real data like test results, exception reports, and support threads via MCP. The post reports that the shelved Files View panel was completed in two weeks, daily test summaries were automated, and team members mostly direct Claude Code to develop new features.

## Practical use

Offers reusable practices for developers maintaining large legacy codebases: a separately versioned context repository, a skills library built on 'reference, don't embed', MCP integrations for data access, and treating context as a shared team asset rather than individual memory in an open-source project.

## Evidence and limitations

This is a self-reported account by a developer ambassador on the official blog, a single case with no independent evaluation; specific timelines (such as completing Files View in two weeks) are self-reported, and results depend on prior context investment and project conditions, so they cannot be generalized.

[Source](https://claude.com/resources/articles/onboarding-claude-code-like-a-new-developer-lessons-from-17-years-of-development)
