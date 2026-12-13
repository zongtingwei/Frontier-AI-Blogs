---
article_id: 22b0273a7c1efebd1635
source_content_hash: df499021e596c939b0e22bafdd48b24c78ec0d7577b7ee52eb207e2bc618ddc0
source_summary_hash: f91e10a25531faba336ca9d03ccd2a95421f3f2bc004df27568c54b01f7dd2c8
generated_at: '2026-12-13T12:41:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: For a single skill, a small set of 10–20 prompts is enough to surface
  regressions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:03+00:00'
  input_hash: c472f4acdd14cb96ddef29ca419dfcf9359bba229ffa7490d0ee1206ef207520
---

# Testing Agent Skills Systematically with Evals

The blog describes an eval-driven approach to iterating on Codex skills: first define behaviors with quantifiable success criteria (outcomes, process, style, efficiency), then demonstrate the full workflow with an example skill that scaffolds a Vite + React + Tailwind demo app. The workflow includes manually triggering the skill via /skills or a $ prefix to expose hidden assumptions, maintaining a CSV of 10–20 prompts with positive and negative cases, recording JSONL traces with codex exec --json and writing deterministic checks (e.g., whether npm install ran, whether package.json was generated), and finally using --output-schema to produce structured rubric JSON for read-only model-based style checks.

## Practical use

Readers can directly reuse the blog's patterns to build an eval pipeline for their own skills: the CSV prompt set, JSONL trace check scripts, and rubric schema are provided as reusable code, suitable for catching skill trigger failures, step deviations, and regressions in CI.

## Evidence and limitations

The content targets Codex's skill mechanism and codex exec command behavior, with a minimal demo skill for teaching purposes. The reported effectiveness reflects the blog author's experience without quantitative cross-scenario eval results, and the 10–20 prompt recommendation is the author's practical suggestion rather than a hard rule.

[Source](https://developers.openai.com/blog/eval-skills)
