---
article_id: 2ffd7e8cb1f550c679e6
source_content_hash: 0aa53fc8862050f839094fd701f754be97f543c24f43a9991675fd5ad215f2b1
source_summary_hash: e846045248b8debaed9a4bbea1c6a59b8d606b16656d5f083325e54f5ea6e74a
generated_at: '2026-11-16T13:15:02+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: a new benchmark built to evaluate how agents reason across visually
  complex files
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:15:02+00:00'
  input_hash: 986dde8b764a1f9fbf043c08aad9f46e15ba17f8a81d73a5a2532f0cfb93ca73
---

# Introducing the Multimodal Knowledge Agent Benchmark

Google and Artificial Analysis launched MKA, or Multimodal Knowledge Agent, to evaluate agents that reason over visually complex files to complete knowledge-work tasks. It covers 10 verticals, 83 occupations, and 200 tasks, each paired with multimodal files and an expert rubric of about 70 checks; scoring weights factual accuracy at 75% and visual design at 25%, with every model run in the same open-source Stirrup agent harness.

## Practical use

MKA can be used to compare agents on visual knowledge work involving charts, engineering drawings, reports, presentations, and spreadsheets, including cost and interaction efficiency.

## Evidence and limitations

The 200 official evaluation tasks are private; the public dataset contains only 10 tasks. The reported agreement between the autorater and domain experts, and model rankings, depend on the tasks, tools, turn budget, and grading method.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark)
