---
article_id: 950c18796bb736c13418
source_content_hash: 920219441b8143f45dce0caa6ee745ff73004d1b856603abf7831d2bcfe28313
source_summary_hash: 75e0540777991d9bf6b8fabf33b7a6fbdf0897e91f8e4a9030ba4719321530b4
generated_at: '2026-11-16T15:49:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "we introduce the CoT-Control evaluation suite, which includes tasks\
  \ that require\n                                                    models to solve\
  \ problems while adhering to CoT instructions"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 143e07e2813153ef4c156628c9fa91d2dc6c201b1f8892e6aa09ffb4f3adf170
---

# Reasoning Models Struggle to Control their Chains of Thought

The report introduces CoT-Control, a benchmark measuring how well reasoning models can follow instructions to modify their chain of thought (e.g., banning a word, using only uppercase letters) while still solving tasks. Built from GPQA, MMLU-Pro, HLE, BFCL, and SWE-Bench Verified into 14,076 instances covering suppression, addition, and style-modification instructions with difficulty tiers, it uses programmatic graders. Across 13 frontier reasoning models, CoT controllability is generally below 10% (DeepSeek R1 as low as 0.1%), far below controllability of final outputs (mostly above 60%); Claude Sonnet 4.5 scores 2.7% on CoT versus 61.9% on output. Controllability rises with model scale but falls with longer reasoning, higher reasoning effort, more RLVR training steps, and harder problems; OLMo-3-RL-Zero-Math's controllability dropped more than an order of magnitude over RL training. Telling models they are being monitored raised controllability by up to 4 percentage points, and GEPA-style adversarial prompt optimization and repeated sampling (pass@10) helped partially, but transfer to unseen instruction types was poor. The authors are cautiously optimistic: current CoT controllability is low enough that CoT monitoring is unlikely to fail for this reason, though the mechanism is unclear, and they recommend frontier labs keep tracking this metric.

## Practical use

Provides a reusable evaluation tool and baseline numbers for CoT-monitoring safety research, useful for comparing models, assessing how RL training or inference settings affect monitorability, and tracking low controllability as a safety-favorable indicator. Failure cases and regression analyses (controllability odds drop ~20% per ~2,000 additional words of reasoning) help characterize how CoT control fails.

## Evidence and limitations

The benchmark uses CoT instruction-following as a proxy, assuming instruction-following training represents a model's ability to control its CoT to evade monitoring, whereas the ideal test—models that spontaneously pursue misaligned goals—is hard to operationalize. The evaluation is limited to prompting (not RL or SFT interventions), covers limited instruction types, and suppression instructions reduce task performance by 6.0–16.7 percentage points, potentially conflating controllability with capability; low controllability also does not guarantee monitorability, and direct optimization pressure on CoT could still undermine it. Results reflect a specific model set as of the March 2026 report and may not hold for future models.

[Source](https://arxiv.org/pdf/2603.05706)
