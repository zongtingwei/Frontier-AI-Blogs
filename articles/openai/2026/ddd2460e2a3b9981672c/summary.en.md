---
article_id: ddd2460e2a3b9981672c
source_content_hash: 4ce88ac3cc1b770ecf1f69eeb91187741cc5a4b7f124eadccc9c10a9500c0c72
source_summary_hash: 150accba1d2f705dea86a412ce9f6eba5c8d3380478ea6e428edf7780f1a1ab4
generated_at: '2026-12-31T05:27:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑5.5 used 30% fewer tokens per agentic coding task than GPT‑5.4
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:27:51+00:00'
  input_hash: cc554c484bf84e889913a7b6991235ce2d79a87629b6d4dc322db8b7eb233203
---

# Warp's big bet on building open source with GPT-5.5

Warp has open-sourced its terminal client and launched an Open Agentic Development model in which humans define goals and oversee outcomes while agents plan, write code, test, and submit pull requests. Warp uses GPT-5.5 to power its open-source contribution-management agent, reporting in internal benchmarks 30% fewer tokens per task than GPT-5.4, and says roughly 90% of the company's internal pull requests are created collaboratively by agents. Its Oz cloud orchestration platform deploys and coordinates agents across local and cloud environments, supporting shared memory, context compression, and scheduled loop workflows.

## Practical use

Offers a concrete look at multi-agent orchestration architecture for the terminal (Oz control plane, evaluation pipelines, LLM-as-a-judge), plus scale figures for enterprise adoption of agent-driven development workflows—useful as a reference for designing long-horizon agent systems.

## Evidence and limitations

The 30% token reduction and 90% pull-request share are Warp's self-reported internal benchmarks or statistics, not independently verified. The blog itself acknowledges the agentic development workflows are early-stage and highly experimental, with scale and growth figures coming from the company.

[Source](https://openai.com/index/warp)
