---
article_id: 09e1fe5d7a6f40d90def
source_content_hash: 05ee6ec38238541be38a60f605625e9974a6a20c3d14620ff02d6988cb136fd0
source_summary_hash: c0fb557aaa29887061893c5db7d3f820bd3eb4a3e877d60a826ca38fa2549fba
generated_at: '2026-11-13T10:45:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Sonnet 5.5 fits best when the task has a clear spec
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:12+00:00'
  input_hash: ad13181020487f5493970baae5881aa03f90da50051bf7b5daa58e738fe26bd4
---

# Building with Claude Sonnet 5.5

The article positions Claude Sonnet 5.5 for everyday development and documentation tasks with clear specs and verifiable outputs, recommending Opus 5.5 for complex long-running work. Anthropic claims it is 30% faster than Sonnet 5 at the same per-token price, cutting cost by up to 30% for most tasks, and describes the then-current million-token context and default adaptive thinking. The guide covers effort tuning, reading response blocks by type, migration changes for tool calling and computer use interfaces, caching, and refusal handling.

## Practical use

Provides a concrete checklist for model selection and API migration, especially helpful for avoiding breakage from default thinking, parameter compatibility, and response structure changes.

## Evidence and limitations

Speed and cost improvements are vendor claims and depend on task and parameters; platform support, pricing, and beta features reflect the time of writing, and migration requires workload evaluation, not just swapping the model ID.

[Source](https://claude.dev/blog/building-with-claude-sonnet-5-5)
