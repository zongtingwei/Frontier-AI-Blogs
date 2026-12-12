# Evaluating and tuning GPT-Live conversations with Audio Understanding

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-11

The blog shows how to use Audio Understanding to analyze GPT-Live recordings and surface issues that transcripts miss, such as mispronounced names, accent mismatches, and dialect drift. Three official examples: adding session prompts to fix the Hindi pronunciation of "Lakshmi"; using Codex in an automated loop to rewrite voice descriptions, raising Madrid-accent adaptation from 1.3/5 to 5/5 (naturalness 4/5 for all); and generating multi-turn synthetic calls to verify Gulf Arabic dialect consistency, with all ten replies across two tests passing. It also covers scoring dimensions, rubric design, and calibration against human raters.

## Practical use

Provides a reusable speech evaluation workflow: define audio-judgeable criteria, compare voices against a rubric, blind-test single changes, and automate tuning loops with Codex given a goal and stop condition—useful for voice assistant developers.

## Evidence and limitations

All scores come from Audio Understanding model judgments, and the cases are based on an official shopping-assistant demo and synthetic calls, with no large-scale user testing or systematic comparison to human evaluation. Accent adaptation scores only reflect performance on example recordings.

[Source](https://developers.openai.com/blog/evaluating-gpt-live-with-audio-understanding)
