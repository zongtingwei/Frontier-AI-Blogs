---
article_id: 72482d63cf32ea56865c
source_content_hash: a348a6c5674017d5efa1a5cd624fc500f6fb6366c56446de67c998a08ede1ad5
source_summary_hash: ea22a856aa657fb1cdfc3e4f1619e46d5975239049b798b5834e65c2d211f455
generated_at: '2026-12-16T12:54:18+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The dataset constructed an evaluation system covering 285 graduate-level
  disciplines and 26,529 professional questions
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:18+00:00'
  input_hash: be12d61be0c406c19bf25cd6b81c7ea57af9f4b75c8d185e8d9d5e6d68021aed
---

# SuperGPQA: A Knowledge and Reasoning Benchmark Covering 285 Disciplines

Built by Doubao Seed and M-A-P, SuperGPQA contains 26,529 multiple-choice questions across 285 graduate-level disciplines, averaging 9.67 options per question, with 42.33% requiring mathematical calculation or formal reasoning. Questions underwent source screening, expert transcription, and three-level quality inspection using rules, LLMs, and experts. Under a common evaluation setup, the team tested 51 models; DeepSeek-R1 reached 61.82% accuracy, while the results indicated substantial gains from instruction tuning and persistent weaknesses on difficult questions and long-tail domains.

## Practical use

It supports analysis of model differences across mainstream and long-tail disciplines, difficulty levels, knowledge recall, and reasoning, with public data, code, and an interdisciplinary comparison framework.

## Evidence and limitations

Scores depend on the stated zero-shot or five-shot protocols, temperature, and token limits and should not be directly compared with other setups. Multiple-choice accuracy is not equivalent to real professional competence, and no independent retesting is supplied.

[Source](https://seed.bytedance.com/en/blog/doubao-seed-team-launched-supergpqa-an-open-source-benchmark-test-set-covering-285-disciplines)
