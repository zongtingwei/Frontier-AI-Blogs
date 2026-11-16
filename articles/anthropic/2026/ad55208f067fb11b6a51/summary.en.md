---
article_id: ad55208f067fb11b6a51
source_content_hash: ff19ae09480e4c1cf838f4a582aca8b1cfda00fcc704b521680a5afdeb33e2ac
source_summary_hash: 8fb552803e050dcefcc3559ea650d1b7a66256b3a9bbaa2a9e133e089a4013ff
generated_at: '2026-11-16T06:35:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: has improved on a longstanding lower bound for the fraction of zeros
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T06:38:35+00:00'
  input_hash: 4bc9f32ac324bbcea80170df366b4a0b353f01a0d1fa6e54ba1c9078703d45ed
---

# Learning more about Claude's mathematical capabilities

Anthropic's blog reports that an unreleased research version of Claude worked on the Riemann hypothesis and, without solving it, improved the lower bound on the fraction of zeta function zeros satisfying the hypothesis from 41.6% to 67.2%. The model did this in Claude Code across two sessions, roughly 31 million output tokens, and coordination of about 60 subagents, combining ideas from Aryan, Baluyot, and others and a 2000 Bombieri paper, with self-checks via numerical verification, mutual review, and arXiv novelty checks. Anthropic mathematicians Levent Alpöge and Ralph Furman verified the result, a Lean formalized proof produced with Eric Easley passed standard verification tools, and experts Brian Conrey and Dan Goldston also reviewed the paper.

## Practical use

Shows a concrete case of how an AI model combines existing analytic number theory results, the verification pipeline (human review plus Lean formalization), and a subagent-based workflow for mathematical exploration.

## Evidence and limitations

The result does not prove the Riemann hypothesis, and the blog does not claim the techniques could lead to a proof. Verification relied on Anthropic's internal mathematicians and a few experts, and the performance reflects a research-version model under specific conditions, not models generally or general mathematical ability.

[Source](https://www.anthropic.com/research/riemann-zeta)
