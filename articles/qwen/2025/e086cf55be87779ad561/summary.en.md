---
article_id: e086cf55be87779ad561
source_content_hash: 1c740eb939ded54defc0a3a715e65f3988b1d95a58d59a316bb40f84df504dc3
source_summary_hash: 9efa08cbad8cbaf688b00428567a975ba40ca65c3ad84b592d5fa9097b6cfead
generated_at: '2026-11-16T12:47:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: ProcessBench aims to measure the model ability to identify erroneous
  steps in mathematical reasoning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:15+00:00'
  input_hash: 50e0a1f5c6b4f72a064bd214005511a19d712d688217528ef4f1e86abe2e20e6
---

# Qwen2.5-Math-PRM and ProcessBench: Process Supervision for Math Reasoning

The blog releases process reward models Qwen2.5-Math-PRM-7B and 72B (fine-tuned from Qwen2.5-Math-Instruct models) for process supervision in mathematical reasoning, along with ProcessBench, a step-level benchmark of 3,400 test cases with error locations annotated by human experts. Official evaluations show PRM-7B exceeding the maj@8 baseline by an average of 1.4% in BoN evaluation and outperforming GPT-4o on ProcessBench while trailing o1-mini; the study also notes bias in evaluating PRMs solely via response-level BoN.

## Practical use

Useful for understanding the state of PRM training and evaluation, limitations of BoN evaluation, and the composition of ProcessBench as a step-level error identification benchmark; models and benchmark were open-sourced for research on reasoning process supervision.

## Evidence and limitations

Evaluation is limited to competition- and Olympiad-level math problems, not other domains; PRMs are of research reference value, and the blog does not validate their real-world application effects; see the two referenced papers for detailed conclusions.

[Source](https://qwenlm.github.io/blog/qwen2.5-math-prm)
