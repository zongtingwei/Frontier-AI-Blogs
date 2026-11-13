---
article_id: 480dd369b21eec5546d2
source_content_hash: 336aa420799d855a9e0a9c8f8bf51fb2db2138037a617a58dd3fe57710ced60a
source_summary_hash: 9427c483cf45ef6c3c54bead61e10bbb5cb20fc9d3c1e3c2a6000f6e3c24d1d5
generated_at: '2026-11-13T10:42:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The security center is guidance based on Anthropic's recommendations,
  not a certification
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: 3e1b8b801e60ed73a0d0eac1127f0185e75bf1e668183c0004b1824d1d1daf66
---

# More visibility and control over Claude Enterprise for security teams

The article describes security and administration updates to Claude Enterprise at the time, including a configurable security center, prompt and tool-call inspection hooks, cross-organization management, plus session sign-out, IP allowlisting, and desktop account restrictions. The security center shows configurations against official recommendations and supports review reports, and local Cowork and unified Claude virtual machines can run supported EDR sensors that report activity to an enterprise security console, with many features in beta.

## Practical use

It helps security teams map which parts of configuration auditing, identity management, data inspection, and endpoint monitoring each control covers, clarifying what enterprise deployment requires.

## Evidence and limitations

The security center is guidance based on Anthropic's recommendations, not a compliance certification; the EDR integration detects but does not block, and it does not cover cloud Cowork sessions. Sign-out does not terminate API keys, already-running cloud sessions, or scheduled tasks.

[Source](https://claude.com/resources/articles/claude-enterprise-security-updates)
