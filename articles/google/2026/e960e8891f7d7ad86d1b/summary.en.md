---
article_id: e960e8891f7d7ad86d1b
source_content_hash: 3c8b073deffc38005cb95875d94cd51f460b36419b31b5a8fc131fa9c2669afc
source_summary_hash: a7f94bc10f98f65a1f8a461fcbb28e261c4fa1a19d0428407b2d9a3fef978389
generated_at: '2026-11-16T07:28:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Genie 4 is our first real-time world model to generate audio natively.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:28:35+00:00'
  input_hash: b15e1632b5e92865ffcc3621484011cc6b34dd896f995e40d30bd15183695a9e
---

# Genie 4: A new generation of world simulation

DeepMind announced a research preview of Genie 4, open to trusted testers, which generates visuals, ambient audio, and interactive dialogue in sync, with scenes editable in real time via natural language. Gemini 3.8 Flash observes the frame, breaks down goals, checks steps, and adjusts plans; a demo also showed Gemini 4 Argon working with Genie 4 to simulate Apptronik's Apollo humanoid robot playing checkers. Testers are exploring film previsualization, historical scene recreation, game prototyping, and enterprise scenario generation, with hybrid world models combining reasoning and pixel simulation listed as a future direction.

## Practical use

Useful for film teams adjusting shots, dialogue, and action in real time, and for game teams exploring interaction prototypes before writing engine code; robotics researchers can reference its goal decomposition and dynamic scene guidance.

## Evidence and limitations

The information comes from official demos and tester feedback, with no quantitative benchmarks or real-robot task success rates; the checkers case is a simulation, not validation on a physical robot. The model is at an early stage—long runs, complex edits, and scene movement can degrade visual detail and object persistence, and complex physics, audio accuracy, text legibility, and spatial accuracy remain limited.

[Source](https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation)
