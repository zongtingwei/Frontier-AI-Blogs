---
article_id: aa49f74f78ef1018611c
source_content_hash: 382aa07e9a4dc8ed369dc445a3f74439189113318b1b8341d3228274ee595233
source_summary_hash: ddc91d547db230f9473d642f9a30f026725280177ee60f3a05a817c9a7377668
generated_at: '2026-12-13T12:41:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: multi-agent implementations typically use 3-10x more tokens than single-agent
  approaches
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:49+00:00'
  input_hash: 008405d97de1c80a315f06c6e1d709156fd98fe24960953b2e632ca4b0f0b5ea
---

# Building multi-agent systems: When and how to use them

This official Anthropic resource article explains when multi-agent systems (multiple LLM instances with independent conversation contexts coordinated by code) outperform single agents. It identifies three applicable scenarios: context pollution, parallelizable subtasks, and specialization of tools or prompts, noting that multi-agent approaches typically consume 3-10x more tokens than single-agent ones. It covers splitting tasks by context boundaries (rather than by work type), five coordination patterns (generator-verifier, orchestrator-subagent, agent teams, message bus, shared state), and highlights the verifier-subagent pattern and its 'premature success declaration' failure risk.

## Practical use

Helps developers decide whether multi-agent architecture is worth adopting, offering migration signals (approaching context limits, managing 15-20+ tools, parallelizable tasks), checklists of good and bad split boundaries, and concrete verifier-subagent implementation code with prompt techniques to prevent shortcuts—directly usable for system design decisions and implementation.

## Evidence and limitations

Conclusions are based on production experience at Anthropic and deployed teams; token multipliers and tool-count thresholds are empirical guidance that may shift as model capabilities improve. Code samples are illustrative snippets needing refinement for production, and the efficiency figures are the authors' own observations or tests, not independent third-party evaluations.

[Source](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them)
