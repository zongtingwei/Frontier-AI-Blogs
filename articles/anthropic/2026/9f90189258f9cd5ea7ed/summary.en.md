---
article_id: 9f90189258f9cd5ea7ed
source_content_hash: 711a41a799f12e3ed1c3754f6151f8854e0c95bddf277567ba4c61405f84ec7f
source_summary_hash: ce433ddd383de0616d9e0192506ae7734ee815201f3b3f2d4607bc82548eeb01
generated_at: '2026-11-13T10:45:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We analyzed millions of human-agent interactions across both Claude
  Code and our public API
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: c57cb15fe7d10f57f655d2721b3228f39170f6c3942481f5253dcc7d8f66c8a5
---

# Measuring AI agent autonomy in practice

The study analyzes millions of interactions across Claude Code and the public API, observing real autonomous run lengths, human oversight, and tool-call risks. The authors report that Claude Code's 99.9th-percentile single-turn duration grew from under 25 minutes to over 45 minutes in three months, while the median stayed around 45 seconds; experienced users more often auto-approve and more often intervene proactively. Most API calls were judged low-risk and reversible, with software engineering about half; the authors recommend stronger post-deployment monitoring and user intervention mechanisms.

## Practical use

Provides metric references for agent monitoring design, including single-turn duration, auto-approval, proactive clarification, and human interruption, and suggests oversight should focus on whether intervention is effective rather than counting approvals.

## Evidence and limitations

Data come only from Anthropic, and classification was inferred by Claude; the API analysis unit is a single tool call, so full workflows cannot be reconstructed and production versus evaluation cannot be reliably distinguished. Run length is only a proxy for autonomy, and observed correlations do not prove causal effects of model upgrades or user experience.

[Source](https://www.anthropic.com/research/measuring-agent-autonomy)
