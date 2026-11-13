---
article_id: 10b59b402b80208a6b65
source_content_hash: ee87bb2a00e509a6d0ada95353fdc1413e75c42f5d8e262f69e184ddf0245373
source_summary_hash: e9230f766105fbe779fbb88ed2c52c8424ddcc3bc9fc2ac8f84339055aacbb12
generated_at: '2026-11-13T10:50:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: each sample is labeled 3 times by separate annotators.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:58+00:00'
  input_hash: db1139e39d0791686aafa9225a8d572c54ebb929c7a4ff64f9b1d49ab9992812
---

# Introducing SWE-bench Verified

SWE-bench Verified selects 500 human-verified tasks from the original benchmark, excluding problems like underspecified descriptions and unfair tests, and pairs them with a Docker-based evaluation environment for reproducibility. 93 developers reviewed 1,699 randomly sampled tasks, each labeled by three annotators and filtered by the most severe opinion. The official report says GPT-4o with the best tested open-source agent scaffold scored 33.2%, up from 16% on the original set, while stressing the need to account for how data filtering affects scores.

## Practical use

Provides methods for coding-agent evaluation including sample review, test validity checks, and difficulty-stratified analysis, and reminds readers that capability assessment should consider both the model and the agent scaffold.

## Evidence and limitations

Conservative filtering may discard valid tasks and shift the difficulty distribution. The data comes from public Python repositories, with training-contamination risk, and static test pass rates do not fully represent real engineering ability or model autonomy risk.

[Source](https://openai.com/index/introducing-swe-bench-verified)
