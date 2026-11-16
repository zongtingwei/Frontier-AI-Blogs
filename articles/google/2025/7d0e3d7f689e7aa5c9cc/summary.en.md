---
article_id: 7d0e3d7f689e7aa5c9cc
source_content_hash: c28ead0bea5115441235fc34d26a8d340a4f69349683e1a2f55f00a9c097a117
source_summary_hash: c48150250f49822301b41fff1390341b3871494890979f76663d0d7881377ebe
generated_at: '2026-11-16T11:21:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Gemini 3 Flash delivers frontier-class performance on PhD-level reasoning
  and knowledge benchmarks like GPQA Diamond
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:37+00:00'
  input_hash: df8ea987d32609a52b3b5b9a1a76d1e94fa1be2ba3fa95b82f03088c7d848894
---

# Gemini 3 Flash: Reasoning Performance, Development Uses, and API Costs

The blog introduced Gemini 3 Flash for multimodal, coding, and agent tasks, with Google reporting 90.4% on GPQA Diamond, 33.7% on HLE without tools, and 78% on SWE-bench Verified. Citing Artificial Analysis, the article described it as three times faster than 2.5 Pro; prices at the time were $0.50 per million input tokens and $3 per million output tokens, with audio input priced at $1 per million tokens. The model also supported processing visual inputs through code execution, with examples covering game generation, deepfake analysis, and document analysis.

## Practical use

It offers a reference for comparing reasoning and coding capabilities against API costs; context caching and the Batch API can be assessed for repeated-context and asynchronous workloads, respectively.

## Evidence and limitations

Benchmark scores do not establish results for a particular business application. The threefold speed claim came from the cited benchmark, while Resemble AI's fourfold improvement in multimodal analysis was a customer case study. The 90% caching cost reduction required repeated token use above certain thresholds, and the Batch API's 50% savings applied to asynchronous processing. Prices and access channels describe the situation at publication.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-3-flash)
