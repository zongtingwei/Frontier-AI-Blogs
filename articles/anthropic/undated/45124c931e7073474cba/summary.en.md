---
article_id: 45124c931e7073474cba
source_content_hash: a76d1b28836469d506ed1393c361960adb88c77ef7ee91111401c23cef935e07
source_summary_hash: 3b7122dc5bf6618b7ed3fa69ff3289823f98de95d44395fc2585962788e925a5
generated_at: '2026-12-13T12:43:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Increased next-day retention 10% across 4,000 users after using Claude's
  large context window
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:37+00:00'
  input_hash: 4f41b300f4e0be6d8fc3d5cbc1119e5c8e75305d749e228ea39592ce52164edf
---

# Juno helps people with chronic illness find patterns in their symptoms with Claude

Juno is an AI health assistant where users describe their condition daily by voice or text; the system combines uploaded medical history and biometric data to generate symptom patterns and doctor-readable summaries. Its voice and text agents run on Claude models: Sonnet handles daily conversation, Opus handles calls to about 50 tools, and Haiku extracts symptoms from conversations and scores their severity. Company-reported figures include a 3-4% lift in first-conversation conversion after switching to Opus, a 10% increase in next-day retention using the large context window, over 100,000 users since the October launch, and a product built and maintained by a two-person team with Claude Code.

## Practical use

Shows how a small team divides work across multiple Claude models to build a health app, including using a system prompt of roughly 4,000 lines instead of fine-tuning. Useful reference for teams designing symptom tracking, motivational conversation, and mobile automated testing (MCP connected to cloud simulators).

## Evidence and limitations

The figures come from an Anthropic customer case study and are Juno's self-reported efficiency metrics, not independently verified. Juno is a consumer health-record tool, not a diagnostic device; the goal of shortening diagnosis time (e.g., compressing the ~7.6-year average rare-disease diagnostic delay) is a founder's vision, not an achieved clinical outcome, and severity inference is based on users' language descriptions rather than clinical assessment.

[Source](https://claude.com/customers/juno)
