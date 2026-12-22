# Anthropic's alignment training interventions

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

The blog describes Anthropic's three main alignment interventions when training Claude: filtering data during pretraining that could cause misalignment or backdoors; using constitution-related synthetic documents, alignment demonstration transcripts, and rewritten transcripts from prior models' RL during supervised fine-tuning; and a two-phase reinforcement learning process where Phase 1 focuses on capability and Phase 2 adds targeted alignment environments with behavioral rewards from LLM graders and preference models. Anthropic reports that these interventions collectively improved multiple measured alignment metrics, while acknowledging imperfect measurement methods and that approaches changed across model generations; in April 2026, production was frozen for about a month to improve review processes.

## Practical use

Helps readers understand the concrete pipeline of frontier model alignment training, the interventions at each stage, and their historical evolution; useful as a reference when researching alignment training methods or designing similar training environments.

## Evidence and limitations

The report is only a snapshot of methods at the time, not a normative guide; intervention effects rely on Anthropic's self-reported evaluations whose methodology has limitations. Models mentioned (such as the Claude Mythos series and Claude Opus 5.5) and the timeline reflect the blog's content at that time, and some details, such as inoculation prompts, were removed from production training after October 2026.

[Source](https://alignment.anthropic.com/training/interventions)
