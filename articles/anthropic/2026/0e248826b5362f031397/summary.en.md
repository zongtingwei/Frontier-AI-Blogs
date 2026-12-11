---
article_id: 0e248826b5362f031397
source_content_hash: d2bb0baf77d4d3a77007255dac8ff7ece9b76ec5f1fbd4734b6ea48a6cb25ba7
source_summary_hash: f21cf692c545ec4fb17bd9ac93c52e8b266f9f8f56a0cc5bab463131299169d4
generated_at: '2026-12-11T03:01:27+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Auto mode reduces permission prompts but doesn't guarantee safety
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:27+00:00'
  input_hash: 34a2ee338c48de64a7600fc6ccb5608db326bb2af10e3e427e2ce1efe397d183
---

# Local Tools in Claude Code Cloud Sessions

The blog announced that Claude Code cloud sessions could work with files and run commands on the user's computer while the Claude desktop app was open and connected there. To start, users had to enable and confirm “Let cloud sessions run commands here in auto mode” in the desktop app, after first enabling “Let your phone and claude.ai start sessions here.” In auto mode, cloud sessions ran commands without asking each time; fewer permission prompts did not guarantee safety.

## Practical use

It allowed cloud sessions to continue work in a local development environment while making the required settings and permission risks explicit.

## Evidence and limitations

At the time, local tool calls were in research preview on Pro, Max, and Ultra plans, on macOS and Linux. Auto mode could run commands locally without individual prompts, and Anthropic explicitly stated that it did not guarantee safety.

[Source](https://claude.com/changelog/local-folders-in-cloud-sessions)
