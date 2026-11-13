# Testing Agent Skills Systematically with Evals

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-22

Using a skill for building React demo apps as an example, the article shows how to turn skill iteration into repeatable evals: define outcome, process, style, and efficiency goals, then build a small prompt set covering explicit invocations, implicit triggers, and negative cases. Run traces are captured via codex exec as JSONL, checked with deterministic rules for commands and files, supplemented by structured rubrics for style review, with build, run, and permission checks added incrementally.

## Practical use

Enables a regression-testing workflow for skills that separately localizes trigger errors, missing execution steps, non-compliant outputs, and rising resource consumption, rather than judging improvement only by final answers.

## Evidence and limitations

This is a hands-on tutorial for a single example skill with no cross-skill effectiveness experiments; file-existence or command-matching checks cover only limited behaviors, and model-based scoring is not equivalent to objective correctness verification.

[Source](https://developers.openai.com/blog/eval-skills)
