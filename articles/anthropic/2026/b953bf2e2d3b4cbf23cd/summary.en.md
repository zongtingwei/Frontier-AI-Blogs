---
article_id: b953bf2e2d3b4cbf23cd
source_content_hash: b4b6dd342a10512e22bb92cd50bfa0161df061ad2f90d46a9ccf1e9b44c3dd0f
source_summary_hash: f1e137ad7d5e930b905fd036ad77eddef631fa36c9b34e30ee4cadeb39f8e16d
generated_at: '2026-12-04T12:17:39+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: An overlay shows elapsed time, turns, and tokens as it goes
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:39+00:00'
  input_hash: 0e05d881435d809e6f2f71e5c16648f48121ca203270a44d5713383b53f78bc0
---

# Claude Code Goal Command Runs Until a Condition Is Met

The post announced that /goal accepted a completion condition, such as all tests passing, and Claude Code would keep looping until that condition was met without continual user instructions. An overlay displayed elapsed time, turns, and tokens during execution. It worked in interactive sessions, with -p, and over Remote Control.

## Practical use

Users could hand off repetitive follow-up for tasks with explicit completion conditions while monitoring progress and token consumption through the overlay.

## Evidence and limitations

Users needed to define the completion condition explicitly; the post described command behavior but gave no task success rates, supported-task boundaries, or resource limits.

[Source](https://claude.com/changelog/claude-code-goal-command)
