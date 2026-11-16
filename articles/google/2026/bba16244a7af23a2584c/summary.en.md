---
article_id: bba16244a7af23a2584c
source_content_hash: 8fa2c8ba51be9cdfb41a1fe2908434bc806989c63c283b51ad7b169603ac4e9d
source_summary_hash: 3264419f5e6f4147dd08a7bf96e06d98e20a3b17d516df2a1b11dd14be259080
generated_at: '2026-11-16T11:07:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: intelligent whole-body control, advanced dexterity, and multi-robot
  collaboration
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:26+00:00'
  input_hash: d7936b501e73ef0f72562236094325751a7c995e55f61f1f1ab92ce8944bc2ac
---

# Gemini Robotics 2: Bringing Whole-Body Intelligence to Robots

Google DeepMind released the Gemini Robotics 2 family with three models: a flagship vision-language-action (VLA) model that can control entire humanoid robots from feet to fingertips and bi-arm robots, enabling whole-body motion and dexterous manipulation; Gemini Robotics ER 2, an embodied reasoning model that understands instructions, plans multi-step tasks lasting several minutes, and adds multi-robot collaboration; and Gemini Robotics On-Device 2, which runs locally and adapts to entirely new robot embodiments within a few hours, typically with fewer than 200 examples. The blog demonstrates controlling Apptronik's Apollo 2 humanoid to walk and place objects, and using the 22-degree-of-freedom SharpaWave hand for fine actions like tying knots and sealing a ziplock bag.

## Practical use

Helps robotics developers and researchers understand how the latest robot foundation models divide responsibilities across VLA, embodied reasoning, and on-device models, the data scale needed for fast adaptation to new embodiments, and the design of multi-robot collaboration and the ASIMOV-Agentic safety benchmark.

## Evidence and limitations

Demonstrations and data are official vendor reports without independent third-party verification; the blog acknowledges movement speed still needs improvement, and the VLA and On-Device models are available only to early-access partners.

[Source](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots)
