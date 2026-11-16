---
article_id: 44827a16f49e65ba8fb3
source_content_hash: cc9d835208ea2157d5fcd8e204802c22660cf6fc9ea481c98e3a10ad524af461
source_summary_hash: 3e33cb5a3a84ae1303239d21768a944d9f69802e66655734a4ac25a4c54261f5
generated_at: '2026-11-16T12:48:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: built on Gemini 2.5 Pro’s visual understanding and reasoning capabilities
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:20+00:00'
  input_hash: 6d46fa93f7b801a16ea5f0b9ae973977561e64c967b7eb1159a1375756665000
---

# Introducing the Gemini 2.5 Computer Use Model for UI-Controlled Agents

Google releases Gemini 2.5 Computer Use, a specialized model built on Gemini 2.5 Pro's visual understanding and reasoning capabilities, enabling agents to interact with graphical user interfaces by clicking, typing and scrolling. The model operates in a screenshot-action loop via the computer_use tool in the Gemini API, supports behind-login operations and end-user confirmation for risky actions. According to official reports, it outperforms leading alternatives on benchmarks including Online-Mind2Web, WebVoyager and AndroidWorld with lower latency (70%+ accuracy, ~225 seconds), optimized primarily for browsers with strong mobile promise and no desktop OS-level optimization yet.

## Practical use

Learn the agent-loop architecture, supported UI actions, safety controls (per-step safety service and system instructions), and how to get started via Google AI Studio and Vertex AI.

## Evidence and limitations

Benchmark numbers are partly self-reported, partly from Browserbase and Google's own evaluations; the model is browser-optimized, desktop OS-level control is not yet optimized, and availability at release was in public preview.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-computer-use-model)
