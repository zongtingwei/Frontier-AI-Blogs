---
article_id: e96de98808fad62cd614
source_content_hash: ce5ce4858e7f8c9fe7e1ef02487106e40e4b4a4ddab6ebf46b8670aaa026712f
source_summary_hash: f06fa528cf94a42692fb7ff538a5ac80736a7299f293fc126ec785c1f0b422a3
generated_at: '2026-11-16T13:02:09+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Qwen2.5-Math mainly supports solving English and Chinese math problems
  through CoT and TIR
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:09+00:00'
  input_hash: 699aedbfe28ee0ed3a32b47d4cd93c8bd04d078d85fa1455cff34acb92e38e9f
---

# Qwen2.5-Math: Mathematical Models with Bilingual and Tool-Integrated Reasoning

The blog releases Qwen2.5-Math base models in 1.5B, 7B, and 72B sizes, matching Instruct models, and a 72B mathematical reward model. The series supports Chinese and English mathematics problems with Chain-of-Thought and Tool-Integrated Reasoning. Training uses expanded mathematical corpora, synthetic data, rejection sampling, and GRPO; the blog reports Instruct results on MATH, GSM8K, AIME, AMC, and other benchmarks and describes decontamination procedures.

## Practical use

It can be used for bilingual mathematical problem solving, code-assisted calculation, and research on how CoT, tool use, and reward models affect mathematical reasoning; the Qwen-Agent demo provides a local TIR experience.

## Evidence and limitations

The official notice advises against using this series for other tasks. Results depend on prompting, decoding, RM@k or TIR settings, and the listed benchmarks. The blog’s leadership claims are official evaluations and do not directly establish accuracy on every mathematical problem or educational setting.

[Source](https://qwenlm.github.io/blog/qwen2.5-math)
