---
article_id: 17ee9f8ee43584f2a545
source_content_hash: 170ee331274bf84a94e46a32e8c85cf5367f3e5d76ceecf2f2e4c62ce02c2d63
source_summary_hash: 089e8ae896b7a4fab74a9804aa94bbb1d852dbbd49bc4fac872e20864b5d3e48
generated_at: '2026-11-16T08:45:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: although it comprises 397 billion total parameters, just 17 billion
  are activated per forward pass
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:53+00:00'
  input_hash: 04fc8dba44c83d6fd304bd87fa1e12fdb106cea31d0995ba3baadb9c9938c0b3
---

# Qwen3.5: Towards Native Multimodal Agents

Qwen officially released Qwen3.5-397B-A17B, the first open-weight model in the Qwen3.5 series, using a hybrid architecture of Gated DeltaNet linear attention and sparse MoE, with 397B total parameters and only 17B activated per forward pass; language and dialect support expanded from 119 to 201. In official evaluations comparing against frontier models such as GPT5.2 and Gemini-3 Pro, it leads on most agent and multimodal benchmarks, and decoding throughput is 8.6x/19.0x that of Qwen3-Max at 32k/256k context. Post-training gains come from large-scale RL task and environment expansion, supported by heterogeneous multimodal training infrastructure and an asynchronous RL framework with 3x-5x end-to-end speedup.

## Practical use

Readers get details on the architecture design, throughput figures, benchmark comparison scores, and evaluation setup for Qwen3.5-397B-A17B; the model can be tried via Qwen Chat or accessed as Qwen3.5-Plus (default 1M context) through Alibaba Cloud Model Studio, with example code showing parameters like enable_thinking and integration with coding tools such as Qwen Code.

## Evidence and limitations

Benchmark scores are self-reported by the model vendor; some items (e.g., BabyVision, V*) used a Code Interpreter, and BrowseComp reports scores for two strategies. Historical comparison scores for SLAKE and PMC-VQA were corrected on March 15, 2026; larger-scale scaling results await future technical reports, and real production performance must be verified independently.

[Source](https://qwen.ai/blog?id=qwen3.5)
