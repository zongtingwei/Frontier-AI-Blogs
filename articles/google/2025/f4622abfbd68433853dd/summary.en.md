---
article_id: f4622abfbd68433853dd
source_content_hash: a47a9603132708e71800daec2f2270dd2f3af9f42ee9924a5fd13281df1be464
source_summary_hash: 737d7b680489beda4d454959dccbfdfbe46e83db388691c7063fb6df9f62ed82
generated_at: '2026-11-16T11:11:52+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: We evaluated Gemini Robotics-ER 1.5 on 15 academic benchmarks including
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:52+00:00'
  input_hash: 43a8232ad27f2ff41c1a286e4c934b6a1c231a40db5ced161360dc115ff06bfb
---

# Gemini Robotics 1.5 Uses Two Models for Robot Planning and Action

The blog introduces two cooperating models: Gemini Robotics-ER 1.5 handles spatial reasoning, tool use, and multi-step planning, while Gemini Robotics 1.5 converts vision and instructions into motor commands, reasons in natural language before acting, and transfers motions across robot embodiments. DeepMind reported state-of-the-art aggregate results for ER on 15 academic benchmarks and internal evaluations, demonstrated transfer among ALOHA 2, Apollo, and Franka, and released an upgraded ASIMOV semantic-safety benchmark.

## Practical use

The work offers a concrete architecture for separating high-level reasoning from low-level VLA execution, decomposing long tasks, transferring skills across embodiments, and evaluating semantic safety.

## Evidence and limitations

Performance and transfer evidence comes primarily from official benchmarks and demonstrations and does not establish general real-world success rates or safety. At publication, ER 1.5 was available through the Gemini API, while Robotics 1.5 was limited to select partners; functions such as collision avoidance still relied on onboard safety subsystems.

[Source](https://deepmind.google/blog/gemini-robotics-15-brings-ai-agents-into-the-physical-world)
