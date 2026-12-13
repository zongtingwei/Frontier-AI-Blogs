---
article_id: 4bd4f467e5f14f910cc4
source_content_hash: 8ef29f6ba3187a8203bd5539f37f7e615ab3d44bb73c137e94271271748e2673
source_summary_hash: c2a01c88e1d744bb34424e47d52b25ea57568c14c443ff9b42ad237e1757d5b4
generated_at: '2026-12-13T12:41:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: giving Opus 4.6 the ability to filter its own tool outputs brought
  accuracy from 45.3% to 61.6%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:57+00:00'
  input_hash: 02701480c80adaae37460cb2c759a883ba09916d8a0299fe70f5feb4b272917c
---

# Agent Harness Design: 3 Patterns for Harnessing Claude's Intelligence

The blog presents three design patterns for building agents around Claude: rely on capabilities the model already has, simplify harness assumptions as the model improves, and set careful guardrails in the harness. Core practices include using tools Claude knows well (bash and text editors), letting the model orchestrate tool calls and filter outputs via code execution, progressively loading context with skills, using compaction and a memory folder for model-managed persistent memory, and controlling safety, cost, and UX through cache optimization and declarative tools. Evaluation data such as BrowseComp illustrate how autonomous orchestration and memory capabilities improve across model versions.

## Practical use

Gives developers a concrete trade-off framework for agent harness design: when to use generic tools, when to grant the model code execution and context management, when to promote actions into specialized tools with typed parameters, and specific principles for maximizing prompt cache hits (put static content first, avoid switching models mid-conversation, use tool search).

## Evidence and limitations

The evaluation figures are Anthropic's self-reported official results for specific model versions and settings (e.g., BrowseComp 45.3%→61.6%; Sonnet 4.5 at 43% with compaction vs. Opus 4.5/4.6 at 68%/84%), not guaranteed to reproduce elsewhere; Claude Code auto-mode was in research preview at writing time; and the Pokémon long-horizon task is a demo, not a rigorous benchmark.

[Source](https://claude.com/resources/articles/harnessing-claudes-intelligence)
