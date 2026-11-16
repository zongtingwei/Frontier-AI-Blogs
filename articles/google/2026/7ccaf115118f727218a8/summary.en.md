---
article_id: 7ccaf115118f727218a8
source_content_hash: f313f32143305ffe1dfc6b446e43bed39bb244bc6bc3a261264c7b0010a15fa4
source_summary_hash: 031e2d55b997ddfe099d5172e343a68f122677af5613d3a7600fab23b92dd00e
generated_at: '2026-11-16T11:07:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: enabling robots to read complex gauges and sight glasses
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:01+00:00'
  input_hash: fa99a45def98d7990488061220e6951da57f26b7b24351a31b477b78bd36a829
---

# Gemini Robotics-ER 1.6: Enhanced Embodied Reasoning for Robots

Google releases Gemini Robotics-ER 1.6, a reasoning-first model for robotics covering visual-spatial understanding, task planning, and success detection, capable of natively calling tools like Google Search, VLAs, or user-defined functions. Compared with Gemini Robotics-ER 1.5 and Gemini 3.0 Flash, it improves pointing, counting, and success detection, and adds instrument reading — a capability developed with Boston Dynamics using agentic vision (visual reasoning combined with code execution) to read pressure gauges, sight glasses, and digital readouts. The model is available via the Gemini API and Google AI Studio.

## Practical use

Developers can learn the model's concrete capabilities — pointing, multi-view success detection, instrument reading — and how to use them, with an official starter Colab provided.

## Evidence and limitations

Benchmark comparisons are self-reported; the single-view and multi-view success detection evals use different examples and are not directly comparable; the model is a preview and real-world robot deployment is not validated.

[Source](https://deepmind.google/blog/gemini-robotics-er-1-6)
