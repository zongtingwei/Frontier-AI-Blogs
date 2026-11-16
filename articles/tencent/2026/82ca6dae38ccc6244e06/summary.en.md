---
article_id: 82ca6dae38ccc6244e06
source_content_hash: 692b2b5b01e841a5f6ba78b89965523617c7ae738bf20b27a5c5168876ad381e
source_summary_hash: 465eada8614c931b4c8619dd0d7bc42ac106a2422943ba652cb28ac6653dabc0
generated_at: '2026-11-16T07:28:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: CL-bench contains 500 complex contexts, 1,899 tasks, and 31,607 verification
  rubrics
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:28:35+00:00'
  input_hash: b8be3ba8fa735c613cb5c46ef4d46e7392feb9e2dac4d32084147e0962c5f701
---

# Tencent Hunyuan releases CL-bench: language models still fall far short at learning from context

Tencent Hunyuan introduces CL-bench, a benchmark testing whether language models can learn new knowledge from context and apply it correctly, with 500 complex contexts, 1,899 tasks, and 31,607 verification rubrics across four scenario types: domain-knowledge reasoning, rule-system application, procedural task execution, and empirical discovery and simulation. Evaluating ten frontier models shows an average solve rate of only 17.2%, with the best, GPT-5.1 (High), at 23.7%; without the context, GPT-5.1 solves less than 1% of tasks, indicating the data is uncontaminated. The main failure mode is ignoring or misusing the context, and inductive tasks often succeed less than 10% of the time.

## Practical use

Useful for understanding how to evaluate in-context learning and the real weaknesses of current frontier models, with practical implications for model selection, data construction, and benchmark design; the benchmark, code, and data are open-sourced, so evaluations are directly reproducible.

## Evidence and limitations

Results come from the team's self-built benchmark and its own evaluations, based on specific task designs and averaged over three runs, and may not generalize to other task types or real deployment scenarios. Increased reasoning effort helps some models more than others, and the post offers no solutions for the identified weaknesses.

[Source](https://hunyuan.tencent.com/blog/100025)
