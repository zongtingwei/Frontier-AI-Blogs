---
article_id: 13b9ad20108a9652aa81
source_content_hash: 3e5954edcd7584353685ff520eb8f1fc5f34696a0d79ef28ae5b215664ed15de
source_summary_hash: 23d6a97f83f2c68b360851fc6d8eb7f957ad35d80dff160911bb6a917681aa08
generated_at: '2026-12-13T13:06:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "improves IH robustness by +10.0% on average across 16 in-\n      \
  \                                               distribution, out-of-distribution,\
  \ and human red-teaming benchmarks"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:07:04+00:00'
  input_hash: 4ab62140110e00f0f13776c101b70cc6951db84b2904d6facc96ef1795ed06ee
---

# OpenAI Technical Report: IH-Challenge RL Training Dataset Improves Instruction Hierarchy Robustness in Frontier LLMs

OpenAI introduces IH-Challenge, a reinforcement learning training dataset for the instruction hierarchy (IH), designed to make models reliably follow priority orderings when system, developer, user, and tool instructions conflict, defending against jailbreaks, system prompt extraction, and agent prompt injection. The dataset follows three principles: tasks stay IF-simple (difficulty comes from IH conflicts, not hard problems), each task can be objectively scored with Python code to avoid reward hacking of LLM judges, and task families are diverse to prevent shortcut learning such as over-refusal. Construction has two phases: offline LLM generation of task skeletons (high-priority instruction, low-priority placeholder, and Python scorer) with filtering, then online adversarial conflict-prompt synthesis during training via a propose-evaluate-revise loop with an unguarded attacker model, training defender GPT-5-Mini with policy gradients. Fine-tuned GPT-5-Mini-R improves IH robustness by an average of 10.0% (84.1% to 94.1%) across 16 in-distribution, out-of-distribution, and human red-team benchmarks, reduces unsafe behavior under safety-spec system prompts from 6.6% to 0.7% while preserving helpfulness, saturates an internal static agent prompt-injection evaluation (0.44 to 1.00), and shows almost no capability regression (GPQA Diamond, AIME 2024, etc.; chat win-rate vs. o1 drops 0.05). Adaptive human red-team attack success falls from 36.2% to 11.7%, and to 7.1% with an output monitor. The dataset is open-sourced on Hugging Face.

## Practical use

Useful for understanding how programmatically verifiable rewards can train the instruction hierarchy with RL; researchers can reuse the open-sourced task skeletons, Python scorers, and online adversarial synthesis pipeline. The ablations (an Anti-Overrefusal subset for controlling over-refusal), comparison of system-level mitigations, and adaptive red-team protocol offer direct reference value for safety training design.

## Evidence and limitations

Results are based on one model (GPT-5-Mini) and OpenAI's internal evaluations (some using LLM judges), and applicability to other models or architectures is unverified; the saturated internal prompt-injection evaluation may understate the ceiling, capability retention is measured by self-reported benchmarks, and adversarial robustness is a current snapshot—the report notes adaptive attacks can keep raising ASR. Conclusions are for research reference and do not guarantee real deployment performance.

[Source](https://arxiv.org/pdf/2603.10521)
