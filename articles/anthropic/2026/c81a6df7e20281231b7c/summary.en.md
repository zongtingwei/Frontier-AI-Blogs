---
article_id: c81a6df7e20281231b7c
source_content_hash: 73961691095fdb6f81ab17490ecb38d65e2c7aa7e58403d2a0a9a803f82dfacf
source_summary_hash: eb8d946cec5c8ed21a365ac10a3f0fbbfd61501e3a052b23dc4fbeb60ae780e0
generated_at: '2026-12-13T12:41:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reaching sub-percent agreement with the reference CLASS implementation
  across its various outputs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:25+00:00'
  input_hash: 1be3a2cae16c0fb1d1208aed101a2472f6739d23b75d5505a44bdcd2af3dfe31
---

# Long-running Claude for scientific computing

Anthropic's Discovery team researcher Siddharth Mishra-Sharma used Claude Code in a multi-day autonomous agent workflow on an HPC cluster—CLAUDE.md plan files, CHANGELOG.md progress memory, a test oracle based on the CLASS reference implementation, Git coordination, and a Ralph loop to prevent premature stopping—to build clax, a JAX-differentiable cosmological Boltzmann solver. The task was outside the author's core expertise, and within days the agent achieved sub-percent agreement with the reference CLASS implementation across various outputs.

## Practical use

Offers a reusable template for long-running autonomous agent coding in academic labs, with concrete practices for progress files, test oracles, SLURM/tmux execution loops, and orchestration—directly useful for well-defined, quantifiable scientific computing tasks like numerical solver rewrites or legacy code migration.

## Evidence and limitations

Results are author-reported: the solver is not production-grade, does not reach acceptable agreement with CLASS across all parameter ranges, test coverage had notable gaps during development, and the agent made domain-novice mistakes. The sub-percent agreement is a single-project demonstration; generalization to other scientific tasks needs independent verification.

[Source](https://www.anthropic.com/research/long-running-claude)
