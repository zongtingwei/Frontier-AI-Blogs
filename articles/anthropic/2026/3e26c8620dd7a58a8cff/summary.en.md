---
article_id: 3e26c8620dd7a58a8cff
source_content_hash: a0dc735102701fc7bd021c7e1a8271686931469ed4187c393da9d2719d0771a4
source_summary_hash: 39b828368a2a92521a2c2dc1b6418bc2833464935471e1aa54886c7a3700c021
generated_at: '2026-11-13T10:48:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: So far, we've found and validated more than 500 high-severity vulnerabilities.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:23+00:00'
  input_hash: 8e9f3c693f77d2d67d700dad9c7e4ea1d6312bb02bca7b5c523cef3a60bddff9
---

# Evaluating and mitigating the growing risk of LLM-discovered 0-days

Anthropic reports that Claude Opus 4.6, operating in virtual machines with standard tools and no task-specific frameworks, has found and validated more than 500 high-severity vulnerabilities in open-source projects. Through GhostScript, OpenSC, and CGIF case studies, the article shows how the model leverages commit history, dangerous-function patterns, and algorithmic reasoning to find and verify issues. The pipeline includes crash checking, deduplication, human verification, and patch development, plus internal activation probes and interventions targeting cyber misuse.

## Practical use

A reference for defensive pipelines combining code reasoning, traditional vulnerability tooling, and human review, particularly for understanding vulnerability trigger conditions beyond coverage metrics.

## Evidence and limitations

Results are vendor-reported and focus on more easily verifiable memory-corruption bugs. Vulnerability validation and patching involved human researchers, so it should not be read as fully automated, and no comprehensive discovery-rate or false-positive comparisons are provided.

[Source](https://www.anthropic.com/research/zero-days)
