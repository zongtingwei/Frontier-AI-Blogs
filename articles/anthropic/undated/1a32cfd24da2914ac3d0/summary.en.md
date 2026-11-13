---
article_id: 1a32cfd24da2914ac3d0
source_content_hash: da1895d3bf9fa895d314cbe0016c98e231488f597d12e279c2cc06e3cf5f9eb9
source_summary_hash: 1758befa6cbacab539b3817bef409c7bdaa7e3051fbd2920512646b5dc9db705
generated_at: '2026-11-13T10:52:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: I built hooks that catch new learnings whenever an error occurs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:05+00:00'
  input_hash: 6db11d5230c4c4603f268e10f9d00b2ac2e84c8ec03fe409738fc553358c0fbf
---

# A Twilio PM on building a self-learning development platform with Claude Code

This interview describes Twilio product manager Michael Carpenter using Claude Code to build Feature Factory, where ideas pass sequentially through architecture, specification, testing, development, review, and documentation subagents. The system uses hooks and skills to record lessons from errors and domain knowledge, packaged as plugins; the interviewee cites faster voice app building and cross-file detection of similar defects. His guidance emphasizes risk tiering, explicit prompting, and expanding autonomous execution only after step-by-step verification.

## Practical use

Useful for designing development agent workflows with continuous improvement, referencing its approach to accumulating domain knowledge, detecting failure modes, and tiered authorization.

## Evidence and limitations

Results and efficiency claims come from a single project owner's self-account with no independent control evaluation; timelines span different project stages, and MCP once silently failed for a long period, so output cannot be fully attributed to the tool's execution.

[Source](https://claude.com/customers/twilio-qa)
