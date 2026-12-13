---
article_id: e7232d52f37fd859a2ad
source_content_hash: bc87e1dcbfa3ba9fd24dcc14e5f545a2c10f6628aa45fbe7d25a1a282342ed6e
source_summary_hash: 6dc9dcc3105d2516e6b6017b2091bfa0191d7d39041ae69ec506109131b8634b
generated_at: '2026-12-13T12:45:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: its binding affinities were 10 times higher than the best designs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:28+00:00'
  input_hash: 3aab7d431f3190480e01a245f35880382785ad10688c666edf73f21b4a90de4f
---

# Announcing Claude Fable 5.1 and Mythos 5.1

Anthropic released Claude Fable 5.1 and Mythos 5.1, a strongly safeguarded version of the same model. The company reports Fable 5.1 scores above Fable 5 on Terminal-Bench 4.0 (55.8%) and CursorBench 3.2.0 (73.4%), and a 75% price cut on cache reads reduces typical workload costs by about 25%; the release also adds an enterprise privacy scheme (EFS), more precise bio and cybersecurity safeguards, and anti-distillation mechanisms. On the scientific side, Mythos 5.1 designed high-affinity protein binders validated in wet-lab experiments by two external institutions, and Fable 5.1 generated a high-resolution elevation map covering roughly one third of Venus's surface from Magellan radar data, released as open source.

## Practical use

Readers get the official benchmark figures for coding, agentic, and scientific tasks, pricing and cache-read cost changes, and application paths for EFS and the Mythos 5.1 trusted access programs (CVP/LSVP). The Venus map and GPU kernel optimization results can be directly referenced or reused by researchers.

## Evidence and limitations

Benchmarks and customer feedback are vendor-reported or partner evaluations, with some evaluations lacking competitor comparisons; OSWorld 2.0 results are not directly comparable to historical ones due to task-set updates. The protein binder results were validated externally on only three targets (EGFR, Nipah G, 15-PGDH) with limited samples; Mythos 5.1 is currently open only to certain US institutions, and safety evaluations under-cover very long contexts and multi-agent scenarios.

[Source](https://www.anthropic.com/claude-fable-and-mythos-5-1)
