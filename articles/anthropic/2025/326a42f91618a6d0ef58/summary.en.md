---
article_id: 326a42f91618a6d0ef58
source_content_hash: c95b2d4655bd2be71c09f64dab2fa088bb9b1a05236016a0829a0e989503fbd6
source_summary_hash: 085d74fbdc0224f557451984c9a3926a40e6259049f1de7d90dbea8c829adabd
generated_at: '2026-11-13T10:50:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The performance of an agent on SWE-bench can vary significantly based
  on this scaffolding
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: a3a3f21b39f5b079cb7ff95c5ccfe92997d7da901d5f6272b4f66167642e14af
---

# Raising the bar on SWE-bench Verified with Claude 3.5 Sonnet

The article reports that an upgraded Claude 3.5 Sonnet, with a simple prompt plus Bash and file-editing tools, achieved a 49% solve rate on SWE-bench Verified, up from the 45% best result cited earlier. The authors stress that the benchmark evaluates the model plus agent scaffolding jointly, and share tool-design details like absolute paths and unique-match string replacement, plus the iterative solve loop of reproducing issues, editing code, and running tests.

## Practical use

Offers concrete interface-design lessons for building coding agents, and explains why tool descriptions, error-proofing, and the evaluation environment significantly affect results.

## Evidence and limitations

Evaluation was limited to the five hundred human-filtered tasks; long trajectories are costly, environment issues and hidden tests affect scores, the implementation lacks image viewing, and the result does not equal general software-development reliability.

[Source](https://www.anthropic.com/research/swe-bench-sonnet)
