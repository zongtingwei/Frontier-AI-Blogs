---
article_id: 4e6348debdc5c0112f79
source_content_hash: 0d008e7cb662a4d1a28992d1de41de9dfb2debc34f5e47321ed77052e61dccf5
source_summary_hash: e3d911123c759a973bcffd7fce85fca150befe38cbfcda8251fec0f57817d76d
generated_at: '2026-12-12T02:42:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We use Audio Understanding to evaluate GPT-Live recordings and pinpoint
  the moments worth replaying
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:43:35+00:00'
  input_hash: e47704bafc25858916bb7b66ebb74cd4db321a18f3f458bcb487af830ffd09c5
---

# Evaluating and tuning GPT-Live conversations with Audio Understanding

The blog shows how to use Audio Understanding to analyze GPT-Live recordings and surface issues that transcripts miss, such as mispronounced names, accent mismatches, and dialect drift. Three official examples: adding session prompts to fix the Hindi pronunciation of "Lakshmi"; using Codex in an automated loop to rewrite voice descriptions, raising Madrid-accent adaptation from 1.3/5 to 5/5 (naturalness 4/5 for all); and generating multi-turn synthetic calls to verify Gulf Arabic dialect consistency, with all ten replies across two tests passing. It also covers scoring dimensions, rubric design, and calibration against human raters.

## Practical use

Provides a reusable speech evaluation workflow: define audio-judgeable criteria, compare voices against a rubric, blind-test single changes, and automate tuning loops with Codex given a goal and stop condition—useful for voice assistant developers.

## Evidence and limitations

All scores come from Audio Understanding model judgments, and the cases are based on an official shopping-assistant demo and synthetic calls, with no large-scale user testing or systematic comparison to human evaluation. Accent adaptation scores only reflect performance on example recordings.

[Source](https://developers.openai.com/blog/evaluating-gpt-live-with-audio-understanding)
