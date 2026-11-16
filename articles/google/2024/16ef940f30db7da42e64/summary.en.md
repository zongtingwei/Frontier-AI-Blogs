---
article_id: 16ef940f30db7da42e64
source_content_hash: c08cd620961499f20faada54f71813e22d1639178281e480ef5cd8a494bc4abe
source_summary_hash: cd92b0d7941ec57f6212f9e8d22aadae03f86e0acf145b8701f60ba31dcc00cc
generated_at: '2026-11-16T11:11:56+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: In extensive real-world evaluations over seven months, the system safely
  orchestrated as many
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:56+00:00'
  input_hash: af2e14976a9774eeec5c0efe1255d48dc3f3ee645c7823d8c554cfa77adf64f1
---

# AutoRT, SARA-RT, and RT-Trajectory Advance Robotics Research

AutoRT used a vision-language model to interpret scenes and an LLM to propose and select tasks. Over seven months in office buildings, it coordinated as many as 20 robots simultaneously and 52 unique robots overall, collecting 77,000 trials across 6,650 tasks, with task restrictions, joint-force limits, and human emergency shutdowns. SARA-RT used up-training to convert quadratic attention to linear complexity; its best models were 10.6% more accurate and 14% faster than RT-2. RT-Trajectory overlaid two-dimensional gripper paths on training videos and achieved 63% success on 41 unseen tasks, compared with 29% for RT-2.

## Practical use

The three systems offer distinct approaches to scaling real-world robot data collection, reducing Transformer control overhead, and reusing motion-trajectory information for generalization.

## Evidence and limitations

The data came from particular office environments under supervised safety conditions and do not establish safe autonomous household use. Speed and success results apply to the reported models and tasks, while integration of all three systems remained a future goal.

[Source](https://deepmind.google/blog/shaping-the-future-of-advanced-robotics)
