# Testing Agent Skills Systematically with Evals

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-22

The blog describes an eval-driven approach to iterating on Codex skills: first define behaviors with quantifiable success criteria (outcomes, process, style, efficiency), then demonstrate the full workflow with an example skill that scaffolds a Vite + React + Tailwind demo app. The workflow includes manually triggering the skill via /skills or a $ prefix to expose hidden assumptions, maintaining a CSV of 10–20 prompts with positive and negative cases, recording JSONL traces with codex exec --json and writing deterministic checks (e.g., whether npm install ran, whether package.json was generated), and finally using --output-schema to produce structured rubric JSON for read-only model-based style checks.

## Practical use

Readers can directly reuse the blog's patterns to build an eval pipeline for their own skills: the CSV prompt set, JSONL trace check scripts, and rubric schema are provided as reusable code, suitable for catching skill trigger failures, step deviations, and regressions in CI.

## Evidence and limitations

The content targets Codex's skill mechanism and codex exec command behavior, with a minimal demo skill for teaching purposes. The reported effectiveness reflects the blog author's experience without quantitative cross-scenario eval results, and the 10–20 prompt recommendation is the author's practical suggestion rather than a hard rule.

[Source](https://developers.openai.com/blog/eval-skills)
