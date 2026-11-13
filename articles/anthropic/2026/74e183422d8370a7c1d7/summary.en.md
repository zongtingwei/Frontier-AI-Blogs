---
article_id: 74e183422d8370a7c1d7
source_content_hash: bbe7b3010fb1b256a89361fbfac79bd4384ae38fe41452dafd6b3cd9075a4076
source_summary_hash: 96c7d77c0ac1f605d6cd815fac3f6a3626fa3085d3446f34b4ff131c5bbc9fa6
generated_at: '2026-11-13T10:47:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Each stage was about understanding what a good investigation looked
  like
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:08+00:00'
  input_hash: 293902610eb9f78e9124356149b7af2a225558dc8a8103889d95c85118d7d83c
---

# How Outtake built a cyber investigator on Claude

The article describes Outtake's Recon Agent, built on Claude Code and the Agent SDK, which collects evidence from impersonation incidents, traces connected infrastructure, and produces attack network graphs and investigation reports; the company says median session length is 16 minutes, with a maximum of two hours. The team first ran manual investigations to define quality standards, then prototyped and migrated to a production runtime framework, iterating tools evaluation-first. Lessons emphasize codifying required steps as guardrails while preserving judgment, and isolating environments to limit damage from prompt injection.

## Practical use

Offers an actionable development path for long-running agents, especially for its quality-standard definition, persistent memory, automated evaluation, and permission isolation designs.

## Evidence and limitations

It is a company case and team account, with no disclosed investigation accuracy, false-positive rates, or independent controlled evaluations; runtime and revenue growth do not directly prove security effectiveness or establish causality between the model and growth.

[Source](https://claude.com/resources/articles/how-outtake-built-a-cyber-investigator-on-claude)
